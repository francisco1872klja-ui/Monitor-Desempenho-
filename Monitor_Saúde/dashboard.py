import psutil
import matplotlib.pyplot as plt
from rich.console import Console
from rich.panel import Panel
from abc import ABC

class SystemMonitor(ABC):
    """
        Pega as informações do computador Como:
        :Consumo de mémoria ram:
        :Consumo de CPU:
    """
    def __init__(self):
        self.__memoria=psutil.virtual_memory()
        self.__cpu=psutil.cpu_percent(interval=1)
        self.__memoriatotal=psutil.virtual_memory().total

    def pegar_informacaos(self):
        memoria=self.__memoria.used
        cpu=self.__cpu
        total=self.__memoriatotal
        return [memoria,cpu,total]

class DeshBord(SystemMonitor):
    """
    Cria um painel onde Mostra as informações do computador
    """
    def __init__(self):
        super().__init__()
        self.__status=self.pegar_informacaos()

    @property
    def memoriatotal(self):
        return self.__memoriatotal
    
    @memoriatotal.setter
    def memoriatotal(self):
        raise AttributeError("Não é possivél alterar esse valor!!")
    
    def viewr(self):
        cont=1
        console=Console()
        for informacao in self.__status:
            if cont ==1:
                memoria=informacao/(1_024**3)
                conteudo=f"[bold blue]Memoria:[purple]{memoria:.1f}[/]%\n"
            elif cont==2:
                conteudo+=f"CPU:[purple]{informacao}[/]%\n"
            else:
                memoria=informacao/(1_024**3)
                conteudo+=f"Total:[purple]{memoria:.1f}[/]%"
            cont+=1
        menu=Panel(conteudo,title="Informações",style="red",border_style="blue",expand=False)
        console.print(menu)
        super().__init__()
        self.__status=self.pegar_informacaos()

class DataLogger(SystemMonitor):
    """
    Armazena o Histórico de medição da CPU e RAM coletados do sistema.
    """
    def __init__(self):
        super().__init__()
        self.__historico_cpu=[]
        self.__historico_ram=[]

    @property
    def medidas_ram(self):
        return f"{sum(self.__historico_ram)/len(self.__historico_ram):.1f}"
    
    @medidas_ram.setter
    def medidas_ram(self):
        raise AttributeError("Não é possível alteral esse atributo!")

    @property
    def medidas_cpu(self):
        return f"{sum(self.__historico_cpu)/len(self.__historico_cpu)}"
    
    def salvar_leitura(self):
        cont=0
        for informacao in self.pegar_informacaos():
            if cont==0:
                self.__historico_ram.append(informacao/(1024**3))
            elif cont ==1:
                self.__historico_cpu.append(informacao)
            else:
                break
            cont+=1

    def ver_historico(self):
        return self.__historico_cpu,self.__historico_ram

class ReportGenerator:
    """
    Gera um Gráfico em formato de PNG
    """
    def __init__(self,data_logger):
        if not isinstance(data_logger,DataLogger):
            raise TypeError("Erro:Não é do tipo DataLogger!")
        self.__datalogger=data_logger

    def gerar_grafico(self,nome_arquivo="Relatorio_Desempenho"):
        console=Console()
        historico_cpu,historico_ram=self.__datalogger.ver_historico()
        plt.title(nome_arquivo)
        plt.plot(historico_cpu,label="CPU (%)")
        plt.plot(historico_ram,label="RAM (%)")
        plt.legend()
        plt.savefig("Relatório.png")
        plt.close()
        console.print("[bold blue]Relatório completo!!")
    