# Dwell on Fly.io Sprites
#
# How this was set up (2027-01-02), so it can be reproduced:
#
#   fly auth login                     # as web3psycho000@gmail.com
#   fly sprites create dwell --skip-console
#   fly sprites use dwell
#   fly sprites exec -s dwell -- bash -c "sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg tesseract-ocr python3-pip"
#   fly sprites exec -s dwell -- bash -c "python3 -m pip install --quiet Pillow"
#   fly sprites file push -s dwell -r --parents agent web sample server.py vercel.json /home/sprite/dwell/
#   fly sprites services register -s dwell http --port 8080 --cwd /home/sprite/dwell --cmd "python3 server.py" --description "Dwell bench + agent on Fly Sprite"
#   fly sprites services start -s dwell http
#   fly sprites config update -s dwell --url-auth public --no-auto-idle
#
# Credentials (GROQ_API_KEY, OWNER_TOKEN) stay OFF the Sprite filesystem.
# Connect them through Sprites connectors (Box) or the service --env flag
# with values passed by the person, never committed.
#
# Live URL:
#   https://http--dwell--default--web3-psycho.sprites.app  (public, HTTP 200)
#   https://dwell-cax6h.sprites.app
#
# Sprites connectors: https://fly.io/dashboard/web3-psycho/sprites/connectors/new
#   (Box connector for the live intake loop is the one to set up; the
#   credential stays off the Sprite).
