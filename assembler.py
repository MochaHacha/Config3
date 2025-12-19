import argparse
import json
import os
import sys

# Коды операций
OP_LOAD_CONST = 48
OP_READ_MEM   = 63
OP_WRITE_MEM  = 45
OP_SGN        = 35

# Парсинг аргументов
def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file")
    parser.add_argument("output_file")
    parser.add_argument("--test", action="store_true")
    return parser.parse_args()

def assemble(input_path):
    instructions = []

    
    with open(input_path, "r", encoding="utf-8") as f:
        program_data = json.load(f)

    if not isinstance(program_data, list):
        print("Ошибка: Корень JSON должен быть списком команд.", file=sys.stderr)
        return []

    for instr_json in program_data:
        cmd = instr_json["cmd"]
        instr_ir = {}
        
        if cmd == "LOAD_CONST":
            instr_ir["A"] = OP_LOAD_CONST
            instr_ir["B"] = int(instr_json["addr"])
            instr_ir["C"] = int(instr_json["const"])
        
        elif cmd == "READ_MEM":
            instr_ir["A"] = OP_READ_MEM
            instr_ir["B"] = int(instr_json["to_addr"])
            instr_ir["C"] = int(instr_json["from_addr"])

        elif cmd == "WRITE_MEM":
            instr_ir["A"] = OP_WRITE_MEM
            instr_ir["B"] = int(instr_json["to_addr"])
            instr_ir["C"] = int(instr_json["value_addr"])

        elif cmd == "SGN":
            instr_ir["A"] = OP_SGN
            instr_ir["B"] = int(instr_json["offset"])
            instr_ir["C"] = int(instr_json["to_addr"])
            instr_ir["D"] = int(instr_json["addr_ptr"]) 
        
        else:
            # Если неизвестная команда
            print(f"Ошибка: Неизвестная команда '{cmd}'", file=sys.stderr)
            continue
        
        
        instructions.append(instr_ir)

    return instructions

def print_test_mode(instructions):
    print("\nTest Mode:")
    for idx, instr in enumerate(instructions):
        fields = [f"{k}={v}" for k, v in instr.items()]
        print(f" {idx}: {' '.join(fields)}")

def main():
    args = parse_args()
    ir = assemble(args.input_file)
    if args.test:
        print_test_mode(ir)
        
if __name__ == "__main__":

    main()

#python assembler.py input.json output.bin --test  

