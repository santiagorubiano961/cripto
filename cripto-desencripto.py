def encriptar(texto):
    cripto={"A":"-*","B":"*---","C":"*-*-","D":"*--","E":"-","F":"--*-","G":"**-","H":"----","I":"--","J":"-***","K":"*-*","L":"-*--","M":"**","N":"*-","O":"***","P":"-**-","Q":"**-*","R":"-*-","S":"---","T":"*","U":"--*","V":"---*","W":"-**","X":"*--*","Y":"*-**","Z":"**--"}
    
    lista=[]
    frase=texto.split()
    for palabras in frase:
        for i in palabras:
            lista.append(cripto[i])
        lista.append(".")
    lista=" ".join(lista)
    return lista   
print(encriptar("HOLA COMO ESTAS"))

def desencriptar(simbolos):
    desencripto={"-*":"A","*---":"B","*-*-":"C","*--":"D","-":"E","--*-":"F","**-":"G","----":"H","--":"I","-***":"J","*-*":"K","-*--":"L","**":"M","*-":"N","***":"O","-**-":"P","**-*":"Q","-*-":"R","---":"S","*":"T","--*":"U","---*":"V","-**":"W","*--*":"X","*-**":"Y","**--":"Z",".":" "}
    
    lista=[]
    texto=simbolos.split(" ")
    for i in texto:
        lista.append(desencripto[i])
    lista="".join(lista)
    lista=lista.replace("."," ")
    return lista

simbolos = input("Escriba el codigo a descodificar: ")
print(desencriptar(simbolos))