from app import create_app

app = create_app()

if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════╗
    ║  Flask Database Connection Setup       ║
    ║         dengan MVC Architecture        ║
    ╚════════════════════════════════════════╝
    
    Buka browser ke: http://localhost:5000
    """)
    app.run(debug=True)