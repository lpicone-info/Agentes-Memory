#!/usr/bin/env python3

import argparse
import json
import os
import shutil
import subprocess
import sys
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo


TZ = ZoneInfo("America/Argentina/Buenos_Aires")

AGENT_ID = "main"

GENERATOR = (
    Path.home()
    / ".openclaw/workspace/memory/genera_metricas.py"
)

RC_OK = 0
RC_SIN_ACTIVIDAD = 3


def localizar_openclaw():
    candidatos = [
        shutil.which("openclaw"),
        str(Path.home() / ".npm-global/bin/openclaw"),
        str(Path.home() / ".local/bin/openclaw"),
        "/usr/local/bin/openclaw",
        "/usr/bin/openclaw",
    ]

    for candidato in candidatos:

        if (
            candidato
            and Path(candidato).is_file()
            and os.access(candidato, os.X_OK)
        ):
            return candidato

    raise RuntimeError(
        "No se encontró el ejecutable 'openclaw'."
    )


def ejecutar_json(cmd, timeout=60):

    proc = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=timeout,
        check=False,
    )

    if proc.returncode != 0:

        detalle = (
            proc.stderr
            or proc.stdout
            or ""
        ).strip()

        raise RuntimeError(
            f"Comando falló con código "
            f"{proc.returncode}: "
            f"{detalle or 'sin detalle'}"
        )

    salida = proc.stdout.strip()

    if not salida:

        raise RuntimeError(
            "El comando no devolvió salida JSON."
        )

    try:

        return json.loads(salida)

    except json.JSONDecodeError as exc:

        raise RuntimeError(
            f"No se pudo interpretar "
            f"la salida JSON: {exc}"
        ) from exc


def listar_sesiones(openclaw):

    return ejecutar_json(
        [
            openclaw,
            "sessions",
            "--agent",
            AGENT_ID,
            "--limit",
            "all",
            "--json",
        ],
        timeout=60,
    )


def obtener_metadata_chat(
    openclaw,
    session_key,
):

    params = json.dumps(
        {
            "sessionKey": session_key,
            "limit": 1,
        },
        separators=(",", ":"),
    )

    data = ejecutar_json(
        [
            openclaw,
            "gateway",
            "call",
            "chat.history",
            "--params",
            params,
            "--timeout",
            "60000",
            "--json",
        ],
        timeout=70,
    )

    return data.get("sessionInfo") or {}


def normalizar_user_id(valor):

    if not valor:
        return None

    valor = str(valor).strip()

    if valor.startswith("googlechat:"):

        valor = valor[
            len("googlechat:"):
        ]

    if valor.startswith("users/"):
        return valor

    return None


def user_id_desde_participantes(
    session,
):

    for participante in (
        session.get("participants")
        or []
    ):

        if not isinstance(
            participante,
            dict,
        ):
            continue

        identity = (
            participante.get("identity")
            or {}
        )

        if (
            identity.get("pluginId")
            != "googlechat"
        ):
            continue

        user_id = normalizar_user_id(
            identity.get("id")
        )

        if user_id:
            return user_id

    return None


def obtener_usuarios_googlechat(
    openclaw,
    sessions_payload,
):

    usuarios = {}

    for session in (
        sessions_payload.get("sessions")
        or []
    ):

        if not isinstance(
            session,
            dict,
        ):
            continue

        session_key = session.get("key")

        if not session_key:
            continue

        # Solo conversaciones directas
        # de Google Chat.
        if (
            ":googlechat:direct:"
            not in session_key
        ):
            continue

        # Primer intento:
        # obtener el usuario desde
        # participants de sessions.list.
        user_id = (
            user_id_desde_participantes(
                session
            )
        )

        nombre = None

        # chat.history nos da
        # sessionInfo completo,
        # incluyendo origin.from
        # y displayName.
        try:

            info = obtener_metadata_chat(
                openclaw,
                session_key,
            )

        except Exception:

            info = {}

        origin = (
            info.get("origin")
            or {}
        )

        user_id_metadata = (
            normalizar_user_id(
                origin.get("from")
            )
        )

        if user_id_metadata:
            user_id = user_id_metadata

        nombre = (
            info.get("displayName")
            or origin.get("label")
            or user_id
        )

        if not user_id:
            continue

        if user_id not in usuarios:

            usuarios[user_id] = {
                "nombre": (
                    nombre
                    or user_id
                ),
                "sesiones": [],
            }

        elif (
            nombre
            and usuarios[user_id]["nombre"]
            == user_id
        ):

            usuarios[user_id][
                "nombre"
            ] = nombre

        usuarios[user_id][
            "sesiones"
        ].append(session_key)

    return usuarios


def ejecutar_generador(
    user_id,
    fecha,
):

    if not GENERATOR.is_file():

        return (
            127,
            "",
            (
                "No existe el generador: "
                f"{GENERATOR}"
            ),
        )

    proc = subprocess.run(
        [
            str(GENERATOR),
            user_id,
            fecha,
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )

    return (
        proc.returncode,
        proc.stdout.strip(),
        proc.stderr.strip(),
    )


def parsear_fecha(valor):

    if valor:

        try:

            return datetime.strptime(
                valor,
                "%Y-%m-%d",
            ).date().isoformat()

        except ValueError:

            raise SystemExit(
                "La fecha debe tener "
                "formato YYYY-MM-DD."
            )

    return (
        datetime.now(TZ)
        .date()
        .isoformat()
    )




def obtener_actividad_original(fecha):
    base = Path(os.environ.get("OPENCLAW_STATE_DIR") or Path.home() / ".openclaw")
    db = base.expanduser() / "agents" / AGENT_ID / "agent/openclaw-agent.sqlite"

    inicio = datetime.fromisoformat(fecha).replace(tzinfo=TZ)
    fin = inicio + timedelta(days=1)

    codigo = """
const { DatabaseSync } = require('node:sqlite');
const { zstdDecompressSync } = require('node:zlib');

const [ruta, desde, hasta] = process.argv.slice(1);
const db = new DatabaseSync(ruta, { readOnly: true });
const actividad = new Map();

try {
    const rows = db.prepare(`
        SELECT w.session_key, t.event_json, t.event_zstd
        FROM transcript_events t
        JOIN session_windows w ON w.session_id = t.session_id
        WHERE w.session_key LIKE '%:googlechat:direct:%'
          AND t.created_at >= ?
          AND t.created_at < ?
          AND COALESCE(
              json_extract(t.event_json, '$.message.role'),
              json_extract(t.navigation_json, '$.navigation.message.role')
          ) = 'user'
    `).all(Number(desde), Number(hasta));

    for (const row of rows) {
        const raw = row.event_json ??
            zstdDecompressSync(Buffer.from(row.event_zstd)).toString('utf8');

        const mensaje = JSON.parse(raw).message;

        if (!mensaje || mensaje.role !== 'user') continue;

        const contenido = mensaje.content;

        const tieneTexto = typeof contenido === 'string'
            ? contenido.trim().length > 0
            : Array.isArray(contenido) && contenido.some(
                c => c && c.type === 'text' &&
                typeof c.text === 'string' &&
                c.text.trim().length > 0
            );

        if (!tieneTexto) continue;

        actividad.set(
            row.session_key,
            (actividad.get(row.session_key) || 0) + 1
        );
    }
} finally {
    db.close();
}

console.log(JSON.stringify(Object.fromEntries(actividad)));
"""

    return ejecutar_json([
        shutil.which("node") or "/usr/bin/node",
        "--no-warnings", "-e", codigo,
        str(db),
        str(int(inicio.timestamp() * 1000)),
        str(int(fin.timestamp() * 1000))
    ], timeout=120)


def main():

    parser = argparse.ArgumentParser(
        description=(
            "Genera metricas diarias "
            "para usuarios "
            "de Google Chat."
        )
    )

    parser.add_argument(
        "fecha",
        nargs="?",
        help=(
            "Fecha a procesar en "
            "formato YYYY-MM-DD. "
            "Por defecto: hoy."
        ),
    )

    args = parser.parse_args()

    fecha = parsear_fecha(
        args.fecha
    )

    try:

        openclaw = (
            localizar_openclaw()
        )

        sessions_payload = (
            listar_sesiones(
                openclaw
            )
        )

        usuarios = (
            obtener_usuarios_googlechat(
                openclaw,
                sessions_payload,
            )
        )

    except Exception as exc:

        print(
            "ERROR | "
            "No se pudieron obtener "
            "las sesiones de OpenClaw: "
            f"{exc}"
        )

        return 1

    print(
        f"Fecha procesada: {fecha}"
    )

    print(
        "Usuarios Google Chat "
        f"detectados: {len(usuarios)}"
    )

    print()

    generadas = 0
    sin_actividad = 0
    errores = 0

    try:
        actividad = obtener_actividad_original(fecha)
    except Exception as exc:
        print(f"ERROR | No se pudo verificar actividad original: {exc}")
        return 1

    claves = {
        clave
        for datos in usuarios.values()
        for clave in datos["sesiones"]
    }

    for clave in sorted(actividad.keys() - claves):
        errores += 1
        print(f"ERROR | Sesion con actividad sin usuario identificado | {clave}")


    for user_id in sorted(
        usuarios,
        key=lambda uid: (
            usuarios[uid]["nombre"]
            or uid
        ).lower(),
    ):

        nombre = (
            usuarios[user_id][
                "nombre"
            ]
            or user_id
        )

        cantidad = sum(
            actividad.get(k, 0)
            for k in set(usuarios[user_id]["sesiones"])
        )

        if cantidad:
            print(f"CON ACTIVIDAD | {nombre} | {cantidad} mensajes originales")

        rc, stdout, stderr = (
            ejecutar_generador(
                user_id,
                fecha,
            )
        )

        if rc == RC_OK:

            generadas += 1
            print(f"OK | {nombre} | {user_id}")

            if stdout:
                print(stdout)
                print()

        elif rc == RC_SIN_ACTIVIDAD:

            if cantidad:
                errores += 1
                print(f"ERROR | {nombre} | {user_id} | "
                      f"Se detectaron {cantidad} mensajes originales, "
                      f"pero no se generaron metricas | {stderr or stdout}")
            else:
                sin_actividad += 1
                print(f"SIN ACTIVIDAD | {nombre} | {user_id}")

        else:

            errores += 1

            detalle = (
                stderr
                or stdout
                or (
                    "código de salida "
                    f"{rc}"
                )
            )

            print(
                f"ERROR | "
                f"{nombre} | "
                f"{user_id} | "
                f"{detalle}"
            )

    print()

    print("Resumen")

    print(
        "Metricas generadas: "
        f"{generadas}"
    )

    print(
        "Usuarios sin actividad: "
        f"{sin_actividad}"
    )

    print(
        "Errores: "
        f"{errores}"
    )

    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
