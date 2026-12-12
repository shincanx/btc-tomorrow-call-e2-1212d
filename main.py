import os

CALL = (
    "BTC closes tomorrow at $48,380 because 33,161 BTC of spot buying since "
    "Dec 5 absorbs Friday's $197.2M ETF outflow, forcing shorts above "
    "$47,792 to cover."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    print(CALL)


if __name__ == "__main__":
    main()
