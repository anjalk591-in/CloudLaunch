from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>Welcome to CloudOps</h1>
        <p>Self-Service Cloud Deployment Platform</p>
        <a href="/api/projects/">Projects API</a><br>
        <a href="/api/deployments/">Deployments API</a><br>
        <a href="/admin/">Admin Panel</a>
    """)