from mazegenerator import MazeGenerator 

def main() -> None:
    """ use maze and generate its data."""
    generator = MazeGenerator(
        size=(15,15), perfect=False,
        seeds=42
    )
    
    seeds=42

    s