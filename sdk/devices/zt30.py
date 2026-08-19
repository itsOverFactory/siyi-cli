from sdk.protocol import SIYIProtocol
import loguru
import struct

class ZT30:
    """
    SIYI ZT30 Camera class for handling communication with the ZT30 device.
    """

    def __init__(self, ip: str, port: int = 37260, timeout: float = 2.0):
        self.proto = SIYIProtocol(ip, port, timeout)

    def __enter__(self):
        self.proto.connect()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.proto.close()

    def get_firmware_version(self) -> tuple[str, str, str]:
        """
        Get the firmware version of the ZT30 camera.

        ACK Examples:
            0x7b 00 02 08 --> Camera FW v0.2.8
            0x7a 00 02 08 --> Gimbal FW v0.2.8
            0x79 00 01 06 --> Zoom FW v0.1.6

        :return: A tuple containing the camera, gimbal, and zoom firmware versions.
        :rtype: tuple[str, str, str]
        """
        resp_data = self.proto.send_command(cmd_id=0x01, need_ack=True)
        if resp_data is None:
            loguru.logger.error("No response received for firmware version request.")
            return None, None, None
        
        camera_fw, gimbal_fw, zoom_fw = struct.unpack("<III", resp_data)

        def format_ver(val):
            b1 = (val >> 16) & 0xFF
            b2 = (val >> 8) & 0xFF
            b3 = val & 0xFF
            return f"v{b1}.{b2}.{b3} ({hex(val)})"

        return format_ver(camera_fw), format_ver(gimbal_fw), format_ver(zoom_fw)

    def return_to_center(self, center_pos: int = 0) -> int:
        """
        Return the gimbal to the center position.

        1 = Return to center
        2 = Center and point down
        3 = Center only
        4 = Point down only

        :param center_pos: Center position value (1-4)
        :type center_pos: int
        :return: Status of the return to center command (1 for success, 0 for failure).
        :rtype: int
        """
        data_payload = struct.pack("<B", center_pos)
        resp_data = self.proto.send_command(cmd_id=0x08, payload=data_payload, need_ack=True)
        if resp_data is None:
            loguru.logger.error("No response received for return to center command.")
            return None
        
        sta = struct.unpack("<B", resp_data)[0]
        return sta

    def get_laser_status(self) -> int:
        """
        Request the status of the laser range finder.

        :return: Status of the laser range finder (1 for active, 0 for inactive).
        :rtype: int
        """
        resp_data = self.proto.send_command(cmd_id=0x31, need_ack=True)
        if resp_data is None:
            loguru.logger.error("No response received for laser range finder status request.")
            return None
        
        status = struct.unpack("<B", resp_data)[0]
        return status

    def set_laser_state(self, enabled: int) -> int:
        """
        Enable or disable the laser range finder.

        :param enabled: 1 to enable, 0 to disable.
        :type enabled: int
        :return: Status of the set laser range finder state command (1 for success, 0 for failure).
        :rtype: int
        """
        data_payload = struct.pack("<B", 1 if enabled else 0)
        resp_data = self.proto.send_command(cmd_id=0x32, payload=data_payload, need_ack=True)
        if resp_data is None:
            loguru.logger.error("No response received for set laser range finder state command.")
            return None
        
        status = struct.unpack("<B", resp_data)[0]
        return status

    def format_sd_card(self) -> int:
        """
        Format the SD card in the ZT30 camera.

        :return: Status of the format SD card command (1 for success, 0 for failure).
        :rtype: int
        """
        resp_data = self.proto.send_command(cmd_id=0x48, need_ack=True)
        if resp_data is None:
            loguru.logger.error("No response received for format SD card command.")
            return None
        
        status = struct.unpack("<B", resp_data)[0]
        return status