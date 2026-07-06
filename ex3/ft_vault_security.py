#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_vault_security.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/06 13:23:47 by danicamp            #+#    #+#            #
#   Updated: 2026/07/06 14:18:08 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def secure_archive(file_name: str,
                   action: int,
                   content: str) -> tuple[bool, str]:
    resp: bool = False
    retorno: str = ""
    print("=== Cyber Archives Security ===\n")
    if (action == 1):
        try:
            print(f"Using 'secure_archive' to write from a {file_name} file")
            with open(f"{file_name}", "w") as file:
                file.write(f"{content}")
            retorno = "Content successfully written to file"
            resp = True
        except Exception as e:
            retorno = f"{e}"
    elif action == 2:
        try:
            print(f"Using 'secure_archive' to read from a {file_name} file")
            with open(f"{file_name}", "r") as file:
                retorno = file.read()
            resp = True
        except Exception as e:
            retorno = f"{e}"
    else:
        retorno = "Invalid action (1-write, 2-read)"
    return (resp, retorno)
