from supabase import create_client

url = "https://edoiwvulrqqiafopcaqj.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImVkb2l3dnVscnFxaWFmb3BjYXFqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODQ3Njg4NTMsImV4cCI6MjEwMDM0NDg1M30.-dGYzvEgRh_BjnFWURbrXEWvu0-Gl_wrpkz4BTIMjaA"

supabase = create_client(url, key)

resultado = supabase.table("predicciones").select("*").execute()

print(resultado)
