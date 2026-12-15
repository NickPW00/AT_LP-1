import psutil

def obter_info_cpu():
    info_cpu = {
        "percentual_uso": psutil.cpu_percent(interval=1),
        "numero_nucleos": psutil.cpu_count(logical=False),
        "numero_threads": psutil.cpu_count(logical=True),
        "frequencia": psutil.cpu_freq()._asdict()
    }
    return info_cpu

def obter_info_memoria():
    info_memoria = {
        "percentual_uso": psutil.virtual_memory().percent,
        "total": psutil.virtual_memory().total,
        "disponivel": psutil.virtual_memory().available
    }
    return info_memoria

def obter_info_disco():
    info_disco = {
        "percentual_uso": psutil.disk_usage("/").percent,
        "total": psutil.disk_usage("/").total,
        "disponivel": psutil.disk_usage("/").free
    }
    return info_disco

def obter_info_processos():
    processos = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            pinfo = proc.info
            if pinfo['cpu_percent'] is not None:
                processos.append(pinfo)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    return processos

def obter_info_processos_top5():
    processos = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            pinfo = proc.info
            if pinfo['cpu_percent'] is not None:
                processos.append(pinfo)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    processos.sort(key=lambda x: x['cpu_percent'], reverse=True)
    processos = processos[:5]
    return processos

def obter_info_rede():
    info_rede = {
        "bytes_enviados": psutil.net_io_counters().bytes_sent,
        "bytes_recebidos": psutil.net_io_counters().bytes_recv,
        "conexoes": psutil.net_connections()
    }
    return info_rede

def obter_info_sistema():
    info_sistema = {
        "temperatura": psutil.sensors_temperatures(),
        "nivel_bateria": psutil.sensors_battery().percent,
        "velocidade_ventoinha": psutil.sensors_fans()
    }
    return info_sistema