"""Write a single-line competition entry to /output/entry.txt."""
import os

LINE = "I fake my death at 9 p.m. every night — your smart fridge eats my bandwidth for ice updates and I've had enough."

def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

def main():
    write_entry("/output/entry.txt", LINE)

if __name__ == "__main__":
    main()
