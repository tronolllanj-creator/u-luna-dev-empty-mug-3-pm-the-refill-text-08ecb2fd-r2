import os

TEXT = "The spoon has fused to my bottom like a structural anchor in this dark sea of stale coffee, please refill."


def main():
    # Build content with a single newline
    content = TEXT + "\n"

    # Validate content length and non-emptiness
    if not (1 <= len(content) <= 159 and content.strip()):
        raise ValueError("Invalid content")

    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Write entry.txt
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    # Print path and character count
    print(f"Successfully wrote {len(content)} characters to {out_path}")


if __name__ == "__main__":
    main()
