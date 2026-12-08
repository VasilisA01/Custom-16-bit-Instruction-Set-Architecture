LOAD V0, 5
LOAD V1, 1

count:
SUB V0, V1
CMP V0, V3
JE end
JMP count

end:
LOAD V5, 11
HALT