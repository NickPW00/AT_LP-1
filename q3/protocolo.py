import json

DELIMITADOR = b"\n"
TAM_RECEPCAO = 1024

class TratamentoJson:
    def __init__(self, sock):
        self.sock = sock
        self.buffer = b""

    def enviar(self, dados):
        mensagem = json.dumps(dados).encode() + DELIMITADOR
        self.sock.sendall(mensagem)

    def receber(self):
        while DELIMITADOR not in self.buffer:
            data = self.sock.recv(TAM_RECEPCAO)
            if not data:
                return None
            self.buffer += data

        linha, self.buffer = self.buffer.split(DELIMITADOR, 1)
        return json.loads(linha.decode())


        