from dashboard import *
import os
from time import sleep

def main():
    sytema=[DeshBord(),DataLogger()]
    report=ReportGenerator(sytema[1])
    while True:
        try:
            os.system("cls")
            sytema[0].viewr()
            sytema[1].salvar_leitura()
            sleep(1)
        except KeyboardInterrupt:
            print("Fechando...")
            break
    report.gerar_grafico()

if __name__ == "__main__":
    main()
