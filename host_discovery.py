from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

hosts = {}

def _handle_PacketIn(event):
    packet = event.parsed
    src = packet.src
    dpid = event.dpid
    port = event.port

    if src not in hosts:
        hosts[src] = (dpid, port)
        log.info("New host: %s at switch %s port %s", src, dpid, port)
        log.info("Current Hosts: %s", hosts)

def launch():
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
