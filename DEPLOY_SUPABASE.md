# Supabase Setup
1) Create project on https://supabase.com (Region: Asia).
2) Project → Settings → API:
   - Copy Project URL
   - Copy Service Role Key
3) SQL Editor → paste `supabase_schema.sql` → RUN.
4) (Optional) Storage → Create bucket "files".
5) On VM:
   echo 'SUPABASE_URL=...'         | sudo tee -a /etc/myapp.env
   echo 'SUPABASE_SERVICE_KEY=...' | sudo tee -a /etc/myapp.env
   sudo systemctl restart myapp

# One-time migration (optional)
source ~/app/venv/bin/activate
python migrate_to_supabase.py
