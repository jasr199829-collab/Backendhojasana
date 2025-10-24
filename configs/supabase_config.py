import os
from supabase import create_client

SUPABASE_URL = "https://hnwfyakmiicqlypktjjz.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imhud2Z5YWttaWljcWx5cGt0amp6Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTgxNzczNzUsImV4cCI6MjA3Mzc1MzM3NX0.saEnvPt6guAGxOiMzUCfjTzw3DSGSqeKlm-d0B3Hfvk"

BUCKET = 'plant'

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
