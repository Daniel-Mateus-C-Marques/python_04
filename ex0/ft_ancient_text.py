#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_ancient_text.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/04 13:18:25 by danicamp            #+#    #+#            #
#   Updated: 2026/07/04 13:52:16 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from typing import IO
import sys


def ft_ancient_text() -> None:
    try:
        if len(sys.argv) != 2:
            raise SyntaxError("Usage: ft_ancient_text.py <file>")
    except Exception as e:
        print(f"{e}")
        return
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        file: IO[str] = open(f"{sys.argv[1]}", "r")
    except Exception as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
        return
    print("---\n")
    count = 1
    for line in file:
        print(f"[FRAGMENT {count:03}] {line}", end="")
        count += 1
    print("\n\n---")
    print("")
    file.close()
    print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    ft_ancient_text()
