from time import sleep
memory = [0] * 65536
registers = [0] * 16
I = 0x0000
IP = 0x0200
flag_equal = False
flag_greater = False
flag_less = False
SP = 0xBDFF
sub_list = []

with open("program.bin", "rb") as f:
	raw_content = f.read()
	program_list = list(raw_content)

for i in range(len(program_list)):
 	memory[0x0200 + i] = program_list[i]

print (f"Loaded {len(program_list)}bytes from program.bin")
print (f"Bytes at 512-520: {memory[512:520]}")

while IP < len(memory):
	high_byte = memory[IP]
	low_byte = memory[IP + 1]
	opcode = (high_byte << 8) | low_byte
	op_type = opcode >> 12
	reg_x = (opcode >> 8) & 0x0F
	reg_y = (opcode >> 4) & 0x0F
	val_nn = opcode & 0xFF
	addr_nnn = opcode & 0xFFF
	print(registers)
	print(f"Command: {op_type}. execyted at IP: {IP}")
	print(f"I: {I}")
	print(f"memory[I]: {memory[I]}")
	print(f"Stack: {memory[:0xBE00][-10:]}")
	IP += 2
	#HALT
	if op_type == 0x0:
		sub_op = opcode & 0x0F
		if sub_op == 0x0:
			print("Halt")
			break
	#NOP
		elif sub_op == 0x1:
			continue
	#WAIT
		elif sub_op == 0x2:
			sleep(registers[reg_x])
		print(f"Sub_op: {sub_op}")
	#SETI
	elif op_type == 0x1:
		I = addr_nnn

	#LOAD
	elif op_type == 0x2:
		registers[reg_x] = val_nn
	#STORE
	elif op_type == 0x3:
		sub_op = opcode & 0x0F
		if sub_op == 0x0:
			memory[I] = registers[reg_x]
	#READ
		elif sub_op == 0x1:
			registers[reg_x] = memory[I]
	#COPY
		elif sub_op == 0x2:
			registers[reg_x] = registers[reg_y]
			print(f"Sub_op: {sub_op}")
	#CMP
	elif op_type == 0x4:
		if registers[reg_x] == registers[reg_y]:
			flag_equal = True
			flag_greater = False
			flag_less = False
		elif registers[reg_x] > registers[reg_y]:
			flag_equal = False
			flag_greater = True
			flag_less = False
		elif registers[reg_x] < registers[reg_y]:
			flag_equal = False
			flag_greater = False
			flag_less = True
	#JMP
	elif op_type == 0x5:
		jump = reg_x
		if jump == 0x0:
			IP = 0x0200 + val_nn
	#JE
		elif jump == 0x1 and flag_equal:
				IP = 0x0200 + val_nn
	#JNE
		elif jump == 0x2 and not flag_equal:
				IP = 0x0200 + val_nn
	#JGT
		elif jump == 0x3 and flag_greater:
				IP = 0x0200 + val_nn
	#JLT
		elif jump == 0x4 and flag_less:
				IP = 0x0200 + val_nn
	#JZ
	elif op_type == 0x6:
		jump = reg_x
		if jump == 0x0:
			if registers[reg_x] == 0:
				IP = 0x0200 + val_nn

	#JNZ
		elif jump == 0x1:
			if registers[reg_x] != 0:
				IP = 0x0200 + val_nn

	#ADD
	elif op_type == 0x7:
		sub_op = opcode & 0x0F
		if sub_op == 0x0:
			registers[reg_x] = (registers[reg_x] + registers[reg_y]) & 0xFF
	#SUB
		elif sub_op == 0x1:
			registers[reg_x] = (registers[reg_x] - registers[reg_y]) & 0xFF
	#MUL
		elif sub_op == 0x2:
			registers[reg_x] = (registers[reg_x] * registers[reg_y]) & 0xFF
	#DIV
		elif sub_op == 0x3:
			if registers[reg_y] == 0:
				print ("ZeroDivisionError")
			else:
				registers[reg_x] = (registers[reg_x] // registers[reg_y]) & 0xFF
	#MOD
		elif sub_op == 0x4:
			if registers[reg_y] == 0:
				print ("ZeroDivisionError")
			else:
				registers[reg_x] = (registers[reg_x] % registers[reg_y]) & 0xFF
			print(f"Sub_op: {sub_op}")
	#Stack
	#PUSH
	elif op_type == 0x8:
		print(reg_x, "|||||||||||", registers[reg_x])
		sub_op = (opcode >> 8) & 0xF
		print("sub_op is equal to: ", sub_op)
		if sub_op == 0x0:
			memory[SP] = registers[reg_x]
			print(f"memory[SP]: {memory[SP]}")
			SP -= 1
			
	#POP
		elif sub_op == 0x1:
			SP += 1
			print(f"memory[SP]: {memory[SP]}")
			registers[reg_x] = memory[SP]
	
	#CALL

		elif sub_op == 0x2:
			target_addr = IP
			memory[SP] = target_addr
			print(f"Memory[SP]: {memory[SP]}")
			SP -= 1
			IP = 0x0200 + val_nn
	#RET
		elif sub_op == 0x3:
			SP += 1
			print(f"memory[SP]: {memory[SP]}")
			IP = memory[SP]
	else:
		print ("Error")


print(registers)