#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────
#  INK & SOUL TATTOO STUDIO — One-Command Setup & Run
#  Usage: bash start.sh
# ─────────────────────────────────────────────────────────────

set -e

BOLD="\033[1m"
GOLD="\033[33m"
GREEN="\033[32m"
RESET="\033[0m"
DIM="\033[2m"

echo ""
echo -e "${GOLD}${BOLD}"
echo "  ██╗███╗   ██╗██╗  ██╗    ██╗  ██╗    ███████╗ ██████╗ ██╗   ██╗██╗     "
echo "  ██║████╗  ██║██║ ██╔╝    ╚██╗██╔╝    ██╔════╝██╔═══██╗██║   ██║██║     "
echo "  ██║██╔██╗ ██║█████╔╝      ╚███╔╝     ███████╗██║   ██║██║   ██║██║     "
echo "  ██║██║╚██╗██║██╔═██╗      ██╔██╗     ╚════██║██║   ██║██║   ██║██║     "
echo "  ██║██║ ╚████║██║  ██╗    ██╔╝ ██╗    ███████║╚██████╔╝╚██████╔╝███████╗"
echo "  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝    ╚═╝  ╚═╝    ╚══════╝ ╚═════╝  ╚═════╝ ╚══════╝"
echo -e "${RESET}"
echo -e "${BOLD}  Tattoo Studio Web Platform${RESET}"
echo -e "${DIM}  Django + Tailwind CSS${RESET}"
echo ""

# ── Python check ──────────────────────────────────────────────
if ! command -v python3 &>/dev/null; then
  echo "❌  python3 not found. Please install Python 3.9+ first."
  exit 1
fi

PY_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo -e "${GREEN}✓${RESET}  Python $PY_VERSION found"

# ── Virtual environment ────────────────────────────────────────
if [ ! -d "venv" ]; then
  echo -e "${GOLD}→${RESET}  Creating virtual environment..."
  python3 -m venv venv
fi

source venv/bin/activate
echo -e "${GREEN}✓${RESET}  Virtual environment active"

# ── Install dependencies ───────────────────────────────────────
echo -e "${GOLD}→${RESET}  Installing dependencies..."
pip install -q -r requirements.txt
echo -e "${GREEN}✓${RESET}  Dependencies installed"

# ── Database setup ─────────────────────────────────────────────
echo -e "${GOLD}→${RESET}  Running migrations..."
python manage.py makemigrations --verbosity 0
python manage.py migrate --verbosity 0
echo -e "${GREEN}✓${RESET}  Database ready"

# ── Media directory ────────────────────────────────────────────
mkdir -p media/gallery/before media/gallery/after media/artists

# ── Create superuser if not exists ────────────────────────────
echo -e "${GOLD}→${RESET}  Setting up admin user..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@inksoul.com', 'admin123')
    print('  ✦ Created admin user: admin / admin123')
else:
    print('  ✦ Admin user already exists')
"

# ── Seed default studio settings ──────────────────────────────
python manage.py shell -c "
from studio.models import StudioSettings
s = StudioSettings.get_settings()
print('  ✦ Studio settings ready:', s.studio_name)
"

echo ""
echo -e "${GOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo ""
echo -e "${BOLD}  🖋  Everything is ready!${RESET}"
echo ""
echo -e "  ${BOLD}Site:${RESET}         http://127.0.0.1:8000"
echo -e "  ${BOLD}Admin Panel:${RESET}  http://127.0.0.1:8000/auth/login"
echo -e "  ${BOLD}Username:${RESET}     admin"
echo -e "  ${BOLD}Password:${RESET}     admin123"
echo ""
echo -e "${DIM}  Change your password at: /django-admin/auth/user/${RESET}"
echo -e "${DIM}  Press Ctrl+C to stop the server${RESET}"
echo ""
echo -e "${GOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo ""

# ── Start server ───────────────────────────────────────────────
python manage.py runserver 0.0.0.0:8000
