import typer 

app = typer.Typer()

@app.command()
def hello():
    typer.echo("Hello from Secrets CLI")

if __name__ == "__main__":
    app()
    