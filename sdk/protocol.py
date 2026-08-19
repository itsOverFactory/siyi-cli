import socket
import struct
import loguru

class SIYIProtocol:
    """
    SIYI Protocol class for handling UDP communication with SIYI devices.
    """
    
    def __init__(self, ip: str, port: int = 37260, timeout: float = 2.0):
        self.ip = ip
        self.port = port
        self.timeout = timeout
        self.seq = 0  # Sequence number for packets
        self._sock = None

    def connect(self):
        """Establish a UDP connection to the SIYI device."""
        self._sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self._sock.settimeout(self.timeout)

    def close(self):
        """Close the UDP connection."""
        if self._sock:
            self._sock.close()
            self._sock = None

    def send_command(self, cmd_id: int, payload: bytes = b"", need_ack: bool = True) -> bytes | None:
        """
        Send a command to the SIYI device and optionally wait for an acknowledgment.

        :param cmd_id: Command ID to send.
        :type cmd_id: int
        :param payload: Optional payload data.
        :type payload: bytes
        :param need_ack: Whether to wait for an acknowledgment.
        :type need_ack: bool
        :return: Response data if need_ack is True, otherwise None.
        :rtype: bytes | None
        :raises RuntimeError: If the socket is not connected.
        """
        if not self._sock:
            raise RuntimeError("Socket is not connected. Call connect() first.")

        # Construct the command packet
        packet = self._build_packet(cmd_id, payload, need_ack)
        self.seq = (self.seq + 1) % 65536  # Increment sequence number
        loguru.logger.debug(f"Sending packet: {packet.hex()} (cmd_id=0x{cmd_id:02X}, seq={self.seq})")

        try:
            self._sock.sendto(packet, (self.ip, self.port))
            data, _ = self._sock.recvfrom(1024)

            if len(data) < 10:
                loguru.logger.error(f"Received packet is too short: {data} ({len(data)} bytes)")
                return None

            data_len = struct.unpack_from("<H", data, 3)[0]
            resp_data = data[8:8 + data_len]
            return resp_data
        except socket.timeout:
            loguru.logger.error(f"Command 0x{cmd_id:02X} timed out waiting for response from device.")
            return None
        except Exception as e:
            loguru.logger.error(f"Error sending command 0x{cmd_id:02X}: {e}")
            return None
        finally:
            self.close()  # Ensure the socket is closed after the operation

    def _build_packet(self, cmd_id: int, payload: bytes, need_ack: bool) -> bytes:
        """
        Build a command packet according to the SIYI protocol specification.

        ========= ======= ======= ==================================================
        Field     Index   Bytes   Description
        ========= ======= ======= ==================================================
        STX       0       2       0x55 0x66
        CTRL      2       1       0x00 = no ack, 0x01 = need ack (2-7 reserved)
        Data_len  3       2       Date field byte length (low byte first)
        SEQ       5       2       Frame sequence number [0-65535] (low byte first)
        CMD_ID    7       1       Command ID
        DATA      8       N       Data
        CRC16     8+N     2       CRC16 check (low byte first)

        :param cmd_id: Command ID to send.
        :type cmd_id: int
        :param payload: Optional payload data.
        :type payload: bytes
        :param need_ack: Whether an acknowledgment is expected.
        :type need_ack: bool
        :return: Constructed command packet.
        :rtype: bytes
        """
        stx = b'\x55\x66'
        ctrl = 0x01 if need_ack else 0x00
        data_len = len(payload)
        header = struct.pack("<2sBHHB", stx, ctrl, data_len, self.seq, cmd_id)
        crc = self._crc16(header + payload) # CRC over full packet, including STX
        return header + payload + struct.pack("<H", crc)
    
    def _crc16(self, data: bytes) -> int:
        """
        Calculate CRC-16/XMODEM checksum for the given data.

        :param data: Data bytes to calculate CRC16 for.
        :type data: bytes
        :return: CRC16 checksum.
        :rtype: int
        """
        crc = 0
        for byte in data:
            crc ^= byte << 8
            for _ in range(8):
                if crc & 0x8000:
                    crc = (crc << 1) ^ 0x1021
                else:
                    crc <<= 1
                crc &= 0xFFFF  # Ensure CRC remains 16-bit
        return crc