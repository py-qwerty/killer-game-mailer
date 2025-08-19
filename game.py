#!/usr/bin/env python3
"""
Enviador de emails para el juego del Asesino con asignación automática
"""

import json
import smtplib
import ssl
import time
import random
from email.message import EmailMessage
from email.utils import formataddr

# ========== LISTA DE JUGADORES ==========
with open("players.json", "r", encoding="utf-8") as f:
    JUGADORES = json.load(f)["players"]

# ========== FORMAS DE ASESINAR ==========
with open("how_to_kill.txt", "r", encoding="utf-8") as f:
    FORMAS_DE_ASESINAR = [line.strip() for line in f if line.strip()]

def obtener_configuracion():
    return {
        "EMAIL_USER": "mathwithstylus@gmail.com",
        "EMAIL_PASS": "cybj dhrb vjsh aomn",
        "SMTP_HOST": "smtp.gmail.com",
        "SMTP_PORT": 587,
    }

def asignar_victimas_y_formas():
    jugadores = JUGADORES.copy()
    random.shuffle(jugadores)
    formas_disponibles = FORMAS_DE_ASESINAR.copy()
    random.shuffle(formas_disponibles)

    while len(formas_disponibles) < len(jugadores):
        extra = FORMAS_DE_ASESINAR.copy()
        random.shuffle(extra)
        formas_disponibles.extend(extra)

    asignaciones = []
    for i, jugador in enumerate(jugadores):
        victima = jugadores[(i + 1) % len(jugadores)]
        asignaciones.append({
            "asesino_nombre": jugador['name'],
            "asesino_email": jugador['email'],
            "victima_nombre": victima['name'],
            "forma_asesinar": formas_disponibles[i],
        })
    return asignaciones

def crear_mensaje(asignacion, subject, from_name, user_email):
    asesino = asignacion['asesino_nombre']
    victima = asignacion['victima_nombre']
    forma = asignacion['forma_asesinar']

    body = f"""¡Hola {asesino}!

🎯 **TU MISIÓN DEL JUEGO DEL ASESINO**

Tu víctima asignada es: **{victima}**

🎯 CÓMO ELIMINAR A {victima.upper()}:
═══════════════════════════════════════
→ {forma}

📋 REGLAS DEL JUEGO:
• Una vez que consigas que {victima} haga la acción, está eliminad@
• Necesitas al menos 1 testigo
• Cuando elimines a {victima}, heredas a su víctima
• No le digas a {victima} que es tu objetivo
• El último superviviente gana

¡Que comience la caza! 🎯

Buena suerte,
{from_name}"""

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = formataddr((from_name, user_email))
    msg["To"] = asignacion['asesino_email']
    msg.set_content(body)
    return msg

def guardar_asignaciones(asignaciones, filename="asignaciones.json"):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(asignaciones, f, ensure_ascii=False, indent=2)
    print(f"📁 Asignaciones guardadas en: {filename}")

def enviar_emails(subject="🎯 Tu Misión Secreta - Juego del Asesino",
                  from_name="Game Master",
                  delay=2,
                  dry_run=False,
                  guardar_archivo=True):
    config = obtener_configuracion()
    asignaciones = asignar_victimas_y_formas()

    if guardar_archivo:
        guardar_asignaciones(asignaciones)

    print(f"\n📤 Enviando {len(asignaciones)} emails...")

    if dry_run:
        for i, a in enumerate(asignaciones, 1):
            print(f"{i}. {a['asesino_nombre']} → {a['victima_nombre']} ({a['forma_asesinar']})")
        return True

    enviados = 0
    errores = 0
    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(config["SMTP_HOST"], config["SMTP_PORT"]) as server:
            server.starttls(context=context)
            server.login(config["EMAIL_USER"], config["EMAIL_PASS"])
            for i, asignacion in enumerate(asignaciones, 1):
                try:
                    msg = crear_mensaje(asignacion, subject, from_name, config["EMAIL_USER"])
                    server.send_message(msg)
                    print(f"✅ {i}/{len(asignaciones)}: {asignacion['asesino_email']}")
                    enviados += 1
                    if i < len(asignaciones) and delay > 0:
                        time.sleep(delay)
                except Exception as e:
                    print(f"❌ Error con {asignacion['asesino_email']}: {e}")
                    errores += 1
    except Exception as e:
        print(f"❌ Error SMTP: {e}")
        return False

    print(f"\n📊 Resumen: {enviados} enviados, {errores} errores")
    return errores == 0

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Organizador del Juego del Asesino")
    parser.add_argument("--subject", "-s",
                        default="🎯 Tu Misión Secreta - Juego del Asesino",
                        help="Asunto del email")
    parser.add_argument("--from-name", "-f",
                        default="Game Master",
                        help="Nombre del remitente")
    parser.add_argument("--delay", "-d", type=int, default=2,
                        help="Segundos entre emails")
    parser.add_argument("--dry-run", action="store_true",
                        help="Modo prueba - no envía emails")
    parser.add_argument("--no-guardar", action="store_true",
                        help="No guardar archivo de asignaciones")
    args = parser.parse_args()

    success = enviar_emails(
        subject=args.subject,
        from_name=args.from_name,
        delay=args.delay,
        dry_run=args.dry_run,
        guardar_archivo=not args.no_guardar
    )
    if not success:
        exit(1)

if __name__ == "__main__":
    main()
