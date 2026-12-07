# -*- coding: utf-8 -*-
"""Скрипт сборки и валидации плагинов SyncProfile:
- Источник правды: src/sync_profile.template.py
- Выходные дистрибутивы:
  - sync_ayugram.plugin (для клиентов AyuGram)
  - sync_exteragram.plugin (для клиентов exteraGram)
  - zwylib.plugin (библиотека-зависимость)
"""
import argparse
import os
import py_compile
import re
import sys

def process_target(content: str, target: str) -> str:
    """Генерирует код плагина под целевой клиент (AYUGRAM или EXTERAGRAM).

    Блоки размечаются директивами в комментариях:
      # [TARGET: AYUGRAM]
      # [TARGET: EXTERAGRAM]
      # [TARGET: ALL]
    """
    res = []
    current_target = "ALL"
    for line in content.splitlines(True):
        stripped = line.strip()
        if stripped.startswith("# [TARGET:") and stripped.endswith("]"):
            raw_tag = stripped[10:-1].strip().upper()
            allowed = [t.strip() for t in raw_tag.split(",")]
            if "ALL" in allowed:
                current_target = "ALL"
            elif target in allowed:
                current_target = target
            else:
                # Target не совпадает с текущим клиентом
                current_target = raw_tag
            continue

        if current_target in ("ALL", target):
            res.append(line)

    return "".join(res)

def extract_version(code: str) -> str:
    match = re.search(r'__version__\s*=\s*["\']([^"\']+)["\']', code)
    return match.group(1) if match else "unknown"

def build_and_verify(check_only: bool = False) -> None:
    root = os.path.dirname(os.path.abspath(__file__))
    template_path = os.path.join(root, "src", "sync_profile.template.py")
    ayugram_path = os.path.join(root, "sync_ayugram.plugin")
    exteragram_path = os.path.join(root, "sync_exteragram.plugin")
    zwylib_path = os.path.join(root, "zwylib.plugin")

    if not os.path.exists(template_path):
        print(f"Error: Template {template_path} not found!", file=sys.stderr)
        sys.exit(1)

    with open(template_path, "r", encoding="utf-8") as f:
        template_content = f.read()

    template_version = extract_version(template_content)

    targets = [
        ("AYUGRAM", ayugram_path, "SyncProfile [AyuGram]"),
        ("EXTERAGRAM", exteragram_path, "SyncProfile [exteraGram]"),
    ]

    for target_name, out_path, title in targets:
        generated = process_target(template_content, target_name)
        gen_version = extract_version(generated)

        if gen_version != template_version:
            print(f"Error: Version mismatch for {target_name} ({gen_version} != {template_version})!", file=sys.stderr)
            sys.exit(1)

        if check_only:
            if not os.path.exists(out_path):
                print(f"Error: {out_path} does not exist!", file=sys.stderr)
                sys.exit(1)
            with open(out_path, "r", encoding="utf-8") as f:
                existing = f.read()
            if existing != generated:
                print(f"Error: {os.path.basename(out_path)} is out of sync with template! Run `python build_plugins.py` to regenerate.", file=sys.stderr)
                sys.exit(1)
            print(f"Check OK: {os.path.basename(out_path)} matches template (v{gen_version})")
        else:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(generated)
            print(f"Generated: {os.path.basename(out_path)} (v{gen_version}, {len(generated.splitlines())} lines, {len(generated.encode('utf-8'))} bytes)")

    # Валидация байткода всех плагинов через py_compile
    plugins_to_compile = [ayugram_path, exteragram_path]
    if os.path.exists(zwylib_path):
        plugins_to_compile.append(zwylib_path)

    for p in plugins_to_compile:
        py_compile.compile(p, doraise=True)
        print(f"Verified bytecode OK: {os.path.basename(p)}")

    print(f"\nAll plugins successfully verified and ready! Single Source Version: {template_version}")

def main():
    parser = argparse.ArgumentParser(description="SyncProfile Plugin Builder & Validator")
    parser.add_argument("--check", action="store_true", help="Check if generated plugins match the template without writing")
    args = parser.parse_args()
    build_and_verify(check_only=args.check)

if __name__ == "__main__":
    main()
