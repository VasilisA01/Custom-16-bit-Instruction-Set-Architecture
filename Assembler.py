bin_output = []
labels = {}
current_addr = 0x0200
opcode_map = {
    "HALT" : (0x0, 0x0),
    "NOP" : (0x0, 0x1),
    "WAIT" : (0x0, 0x2),
    "SETI" : (0x1, 0x0),
    "LOAD" : (0x2, 0x0),
    "STORE" : (0x3, 0x0),
    "READ" : (0x3, 0x1),
    "COPY" : (0x3, 0x2),
    "CMP" : (0x4, 0x0),
    "JMP" : (0x5, 0x0),
    "JE" : (0x5, 0x1),
    "JNE" : (0x5, 0x2),
    "JGT" : (0x5, 0x3),
    "JLT" : (0x5, 0x4),
    "JZ" : (0x6, 0x0),
    "JNZ" : (0x6, 0x1),
    "ADD" : (0x7, 0x0),
    "SUB" : (0x7, 0x1),
    "MUL" : (0x7, 0x2),
    "DIV" : (0x7, 0x3),
    "MOD" : (0x7, 0x4),
    "PUSH" : (0x8, 0x0),
    "POP" : (0x8, 0x1),
    "CALL" : (0x8, 0x2),
    "RET" : (0x8, 0x3)
}
reg_map = {
    "V0" : 0,
    "V1" : 1,
    "V2" : 2,
    "V3" : 3,
    "V4" : 4,
    "V5" : 5,
    "V6" : 6,
    "V7" : 7,
    "V8" : 8,
    "V9" : 9,
    "VA" : 10,
    "VB" : 11,
    "VC" : 12,
    "VD" : 13,
    "VE" : 14,
    "VF" : 15
}

from pathlib import Path

asm_dir = Path(".")

for asm_file in sorted(asm_dir.rglob("*.asm")):                       # <-- inside loop (2 indent levels)
    with open(asm_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            line = line.replace(",", " ")
            lst = line.split(";")
            lst = lst[0]
            lst = lst.split()
            if not lst:
                continue
            if lst[0].endswith(":"):
                clean_name = lst[0].strip(":")
                labels[clean_name] = current_addr
            else:
                current_addr += 2

        f.seek(0)

        for line in f:
            line = line.strip()
            line = line.replace(",", " ")
            lst = line.split(";")
            lst = lst[0]
            lst = lst.split()
            if not lst:
                continue
            if lst[0].endswith(":"):
                continue
            cmd = lst[0].upper()
            op, sub_op = opcode_map[cmd]
            arg1 = lst[1] if len(lst) > 1 else None
            arg2 = lst[2] if len(lst) > 2 else None
            if len(lst) == 1:
                instruction = op << 12 | sub_op
            elif len(lst) == 2:
                if arg1 in labels:
                    target_addr = labels[arg1]
                    instruction = (op << 12) | (sub_op << 8) |  (target_addr & 0xFF)
                elif arg1.startswith("0x"):
                    target_addr = int(arg1, 16)
                    instruction = (op << 12) | (sub_op << 8) |  (target_addr & 0xFF)
                elif  arg1.startswith("V") and arg1 in reg_map:
                    reg1 = reg_map[arg1]
                    instruction = (op << 12) | (reg1 << 8) | sub_op
                else:
                    val = int(arg1)
                    instruction = (op << 12) | (val & 0x0FFF)
            elif len(lst) == 3:
                reg1 = reg_map[arg1]
                if arg2 and arg2.startswith("V") and arg2 in reg_map:
                    reg2 = reg_map[arg2]
                    instruction = (op << 12) | (reg1 << 8) | (reg2 << 4) | sub_op
                elif arg2 and arg2 in labels:
                    target_addr = labels[arg2]
                    instruction = (op << 12) | (reg1 << 8) | (target_addr & 0x0FF)
                else:
                    val = int(arg2[2:], 16) if arg2.startswith("0x") else int(arg2)
                    instruction = (op << 12) | (reg1 << 8) | (val & 0xFF)
            bin_output.append((instruction >> 8) & 0xFF)
            bin_output.append(instruction & 0xFF)

print(lst)
print(bin_output)

raw_data = bytes(bin_output)

with open ("program.bin", "wb") as f2:
    f2.write(raw_data)
    print("Assembly successful! program.bin created.")
