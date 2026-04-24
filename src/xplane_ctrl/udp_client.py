"""
UDP client for communicating with X-Plane 12.

X-Plane uses a binary UDP protocol. This module must implement:
  - RREF packets: subscribe to DataRefs and receive float values
  - DREF packets: write float values to DataRefs
  - Socket lifecycle management

Protocol reference:
  https://developer.x-plane.com/article/data-set-output-table/

Ports (defaults):
  - Send to X-Plane:      49000
  - Receive from X-Plane:  49001

Packet formats (little-endian):
  RREF subscribe: b"RREF\\x00" + struct.pack("<ii", freq_hz, index) + dref_name.ljust(400, b"\\x00")
  RREF response:  b"RREF" + N * struct.pack("<if", index, value)
  DREF write:     b"DREF\\x00" + struct.pack("<f", value) + dref_name.ljust(500, b"\\x00")
"""

import socket
import struct
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class XPlaneUDP:
    """Low-level UDP interface to X-Plane 12.

    TODO — implement the following methods:

    __init__(self, xp_host, xp_port, local_port, timeout)
        Create a UDP socket, bind to local_port for receiving responses.

    subscribe_dref(self, dref: str, freq_hz: int) -> int
        Build and send an RREF packet to request periodic DataRef updates.
        Return a subscription index so responses can be mapped back.

    unsubscribe_dref(self, dref: str) -> None
        Send an RREF packet with freq=0 to stop updates for a DataRef.

    receive_rref(self) -> dict[str, float]
        Read one UDP packet, parse the RREF response into {dref_name: value}.

    set_dref(self, dref: str, value: float) -> None
        Build and send a DREF packet to write a value into X-Plane.

    send_control(self, elevator, aileron, rudder, throttle, gear, flaps) -> None
        Convenience wrapper: calls set_dref for each control axis.
        Values are -1 to 1 for surfaces, 0 to 1 for throttle.

    close(self) -> None
        Unsubscribe all, close socket.
    """

    def __init__(
        self,
        xp_host: str = "127.0.0.1",
        xp_port: int = 49000,
        local_port: int = 49001,
        timeout: float = 3.0,
    ):
        raise NotImplementedError("TODO: create and bind UDP socket")

    def subscribe_dref(self, dref: str, freq_hz: int = 10) -> int:
        raise NotImplementedError("TODO: build RREF packet, send, track index")

    def unsubscribe_dref(self, dref: str) -> None:
        raise NotImplementedError("TODO: send RREF with freq=0")

    def receive_rref(self) -> dict[str, float]:
        raise NotImplementedError("TODO: recvfrom, parse RREF response")

    def set_dref(self, dref: str, value: float) -> None:
        raise NotImplementedError("TODO: build DREF packet, sendto")

    def send_control(
        self,
        elevator: float = 0.0,
        aileron: float = 0.0,
        rudder: float = 0.0,
        throttle: float = -1.0,
        gear: float = -1.0,
        flaps: float = -1.0,
    ) -> None:
        raise NotImplementedError("TODO: call set_dref for each axis")

    def close(self) -> None:
        raise NotImplementedError("TODO: cleanup")

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()
