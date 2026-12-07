LOAD V1, 3
LOAD V2, 1
LOAD V3, 1

start:
ADD V2, V3
CMP V1, V2
JE end
JMP  start 

end:
LOAD V5, 22
HALT