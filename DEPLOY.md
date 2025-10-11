## Deploy on Oracle Free VM (Ubuntu 22.04)
sudo apt update && sudo apt install -y python3-pip unzip
mkdir -p ~/app && cd ~/app
python3 -m venv venv && source venv/bin/activate
# Upload repo files into ~/app (WinSCP), then:
pip install -r requirements.txt

# Secrets (token + Supabase keys):
echo 'API_TOKEN=YOUR_TELEGRAM_BOT_TOKEN'        | sudo tee /etc/myapp.env
echo 'SUPABASE_URL=https://xxxx.supabase.co'    | sudo tee -a /etc/myapp.env
echo 'SUPABASE_SERVICE_KEY=YOUR_SERVICE_KEY'    | sudo tee -a /etc/myapp.env
sudo chmod 600 /etc/myapp.env

# 24/7 service:
sudo cp myapp.service /etc/systemd/system/myapp.service
sudo systemctl daemon-reload
sudo systemctl enable --now myapp
sudo systemctl status myapp
journalctl -u myapp -f

crontab -e
# daily at 2 AM
0 2 * * * /home/ubuntu/app/venv/bin/python /home/ubuntu/app/backup.py >> /home/ubuntu/backup.log 2>&1
