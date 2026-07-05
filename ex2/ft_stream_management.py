#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_stream_management.py                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/05 14:09:44 by danicamp            #+#    #+#            #
#   Updated: 2026/07/05 14:35:05 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
from typing import IO


def ft_stream_management() -> None:
    try:
        if len(sys.argv) != 2:
            raise SyntaxError("Usage: ft_ancient_text.py <file>")
    except Exception as e:
        print(f"[STDERR] {e}", file=sys.stderr)
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'", file=sys.stderr)
    try:
        file: IO[str] = open(f"{sys.argv[1]}", "r")
    except Exception as e:
        print(f"[STDERR] Error opening file '{sys.argv[1]}': {e}",
              file=sys.stderr)
        return
    print("---\n")
    count: int = 1
    lines: list[str] = []
    for line in file:
        print(f"[FRAGMENT {count:03}] {line}", end="")
        if "\n" in line:
            lines.append(line.replace("\n", "#\n"))
        elif len(line) > 1:
            lines.append(line + "#")
        count += 1
    print("\n\n---")
    print("")
    file.close()
    print(f"File '{sys.argv[1]}' closed.\n")
    print("Transform data:")
    print("---\n")
    for line in lines:
        print(f"{line}", end="")
    print("\n\n---")
    print("Enter new file name (or empty): ", end="", flush=True)
    new_file_name: str = str(sys.stdin.readline().strip())
    print("")
    if len(new_file_name) == 0:
        print("Not saving data.")
    else:
        try:
            new_file: IO[str] = open(f"{new_file_name}", "w")
        except Exception as e:
            print(f"[STDERR] Error opening file '{new_file_name}': {e}")
            return
        for line in lines:
            new_file.write(line)
        print(f"Saving data to {new_file_name}")
        print(f"Data saved in file {new_file_name}")
        new_file.close()


if __name__ == "__main__":
    ft_stream_management()
