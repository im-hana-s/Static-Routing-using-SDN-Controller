from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

def install_flow(connection, in_port, out_port):
    msg = of.ofp_flow_mod()
    msg.match = of.ofp_match(in_port=in_port)
    msg.actions.append(of.ofp_action_output(port=out_port))
    connection.send(msg)

def _handle_ConnectionUp(event):
    log.info("Switch %s connected", event.dpid)

    # Static routing rules
    # s1
    if event.dpid == 1:
        install_flow(event.connection, 1, 2)
        install_flow(event.connection, 2, 1)

    # s2
    elif event.dpid == 2:
        install_flow(event.connection, 1, 2)
        install_flow(event.connection, 2, 1)

    # s3
    elif event.dpid == 3:
        install_flow(event.connection, 1, 2)
        install_flow(event.connection, 2, 1)

def launch():
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
