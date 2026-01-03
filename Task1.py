import argparse
import shutil
from pathlib import Path


def copy_files(src_dir, dest_dir, dest_root):
    try:
        for item in src_dir.iterdir():
            try:
                item_resolved = item.resolve()
            except OSError:
                print(f"Не вдалося отримати шлях: {item}")
                continue

            if item.is_dir():
                if item_resolved == dest_root or dest_root in item_resolved.parents:
                    continue
                copy_files(item, dest_dir, dest_root)
            elif item.is_file():
                ext = item.suffix.lower().lstrip(".") or "no_extension"
                target_dir = dest_dir / ext
                target_dir.mkdir(parents=True, exist_ok=True)
                try:
                    shutil.copy2(item, target_dir / item.name)
                except OSError as exc:
                    print(f"Помилка копіювання {item}: {exc}")
    except OSError as exc:
        print(f"Помилка доступу до директорії {src_dir}: {exc}")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання файлів із сортуванням за розширеннями."
    )
    parser.add_argument("source", type=Path, help="Шлях до вихідної директорії")
    parser.add_argument(
        "destination",
        type=Path,
        nargs="?",
        default=Path("dist"),
        help="Шлях до директорії призначення (за замовчуванням dist)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    source_dir = args.source
    dest_dir = args.destination

    if not source_dir.exists() or not source_dir.is_dir():
        print("Вихідна директорія не існує або не є директорією.")
        return

    dest_dir.mkdir(parents=True, exist_ok=True)

    try:
        dest_root = dest_dir.resolve()
    except OSError:
        print("Не вдалося отримати шлях до директорії призначення.")
        return

    copy_files(source_dir, dest_dir, dest_root)


if __name__ == "__main__":
    main()
