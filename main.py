import typer
from typing import Annotated, Literal
import loguru
from sdk.devices.zt30 import ZT30

app = typer.Typer(help="A CLI tool for interacting with the Siyi devices.")
zt30_app = typer.Typer(help="Commands for the SIYI ZT30.")

app.add_typer(zt30_app, name="zt30")

# Global options for the CLI tool
DEFAULT_IP = "192.168.144.25"
DEFAULT_PORT = 37260

# SIYI ZT30 commands

@zt30_app.command("fw_ver")
def zt30_get_fw_ver():
    """Get the firmware version of the SIYI ZT30 camera."""
    with ZT30(ip=DEFAULT_IP, port=DEFAULT_PORT) as zt30:
        camera_fw, gimbal_fw, zoom_fw = zt30.get_firmware_version()
        if camera_fw and gimbal_fw and zoom_fw:
            loguru.logger.info("=== Firmware Version ===")
            loguru.logger.info(f"Camera Firmware: {camera_fw}")
            loguru.logger.info(f"Gimbal Firmware: {gimbal_fw}")
            loguru.logger.info(f"Zoom Firmware:   {zoom_fw}")
        else:
            loguru.logger.error("Failed to retrieve firmware versions.")

@zt30_app.command("hw_id")
def zt30_get_hw_id():
    """Get the hardware ID of the SIYI ZT30 camera (first 2 bytes of the ACK response are the product code ID)."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("autofocus")
def zt30_autofocus(
    auto_focus: Annotated[bool, typer.Option(help="Trigger one-shot autofocus.")],
    touch_x: Annotated[int, typer.Option(help="X coord, range is the width of the video stream resolution.")],
    touch_y: Annotated[int, typer.Option(help="Y coord, range is the height of the video stream resolution.")]
):
    """Trigger one-shot autofocus. In zoom dual-stream stitched view, touch_x coord is half the video stream resolution."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("manual_zoom")
def zt30_manual_zoom(
    zoom: Annotated[int, Literal[-1, 0, 1], typer.Argument(help="1: Zoom in, 0: Stop zoom, -1: Zoom out.")],
):
    """Manual zoom control. 1: Zoom in, 0: Stop zoom, -1: Zoom out."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("manual_focus")
def zt30_manual_focus(
    focus: Annotated[int, Literal[-1, 0, 1], typer.Argument(help="1: Far view, 0: Stop focus, -1: Near view.")],
):
    """Manual focus control. 1: Far view, 0: Stop focus, -1: Near view."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("gimbal_pan_tilt")
def zt30_gimbal_pan_tilt(
    turn_yaw: Annotated[int, typer.Argument(min=-100, 
                                            max= 100, 
                                            help="Positive for right, negative for left. The higher the value, " \
                                                 "the faster the rotation speed. 0 to stop the rotation.")],
    turn_pitch: Annotated[int, typer.Argument(min=-100, 
                                              max=100,
                                              help="Positive for up, negative for down. The higher the value, " \
                                                   "the faster the rotation speed. 0 to stop the rotation.")],
):
    """Control the gimbal's pan and tilt. Sending 0 stops the rotation."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("rtc")
def zt30_return_to_center(
    center_pos: Annotated[int, Literal[1, 2, 3, 4], typer.Argument(help="1: Return to center, " \
                                                                        "2: Center and point down, " \
                                                                        "3: Center only, " \
                                                                        "4: Point down only.")] = 1
):
    """Return the gimbal to one of four predefined center positions (1-4)."""
    with ZT30(ip=DEFAULT_IP, port=DEFAULT_PORT) as zt30:
        status = zt30.return_to_center(center_pos=center_pos)
        if status is not None:
            loguru.logger.info("=== Return to Center Status ===")
            loguru.logger.info(f"Status: {status} ({'Success' if status == 1 else 'Failure'})")
        else:
            loguru.logger.error("Failed to execute return to center command.")

@zt30_app.command("camera_sys_info")
def zt30_camera_sys_info():
    """Get the camera system information."""
    loguru.logger.warning("Not implemented yet.")

# TODO: Look into 0x0C: Photo Capture, Recording, etc.
# TODO: Look into 0x0B: Function Feedback Information Return

@zt30_app.command("gimbal_attitude")
def zt30_gimbal_attitude():
    """
    Get the gimbal's current attitude (yaw, pitch, roll) and velocities. 
    Divide response data by 10 to get actual angle with 1 decimal precision.
    """
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("set_gimbal_attitude")
def zt30_set_gimbal_attitude(
    yaw: Annotated[int, typer.Argument(help="Yaw angle in degrees (1 decimal precision, so 605 = 60.5 degrees).")],
    pitch: Annotated[int, typer.Argument(help="Pitch angle in degrees (1 decimal precision, so 605 = 60.5 degrees).")],
):
    """
    Set the gimbal's attitude (yaw, pitch) to specific angles (1 decimal precision, so 605 = 60.5 degrees).
    Divide response values by 10 to get actual angle with 1 decimal precision.
    """
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("absolute_zoom")
def zt30_absolute_zoom(
    absolute_movement_int: Annotated[int, typer.Argument(help="Integer part of the target zoom multiplier (0x1 to 0x1E).")],
    absolute_movement_float: Annotated[float, typer.Argument(help="Decimal part of the target zoom multiplier (0x0 to 0x9).")],
):
    """Absolute zoom control with auto focus."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("video_stitching_mode")
def zt30_video_stitching_mode():
    """Get the current video stitching mode."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("set_video_stitching_mode")
def zt30_set_video_stitching_mode(
    mode: Annotated[int, typer.Argument(min=0, max=8, help="Video stitching modes (0-8). See docs for details.")],
):
    """Set the video stitching mode."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("get_temp_point")
def zt30_get_temp_point(
    x: Annotated[int, typer.Argument(help="X coordinate of the point to measure temperature.")],
    y: Annotated[int, typer.Argument(help="Y coordinate of the point to measure temperature.")],
    get_temp_flag: Annotated[int, Literal[0, 1, 2], typer.Argument(help="0: Disable measurement, 1: Measure once, " \
                                                                        "2: Continuous measurement (5hz).")],
):
    """Get the temperature at a specific point (x, y) in the video stream."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("get_temp_regional")
def zt30_get_temp_regional(
    startx: Annotated[int, typer.Argument(help="X coordinate of the top-left corner of the region.")],
    starty: Annotated[int, typer.Argument(help="Y coordinate of the top-left corner of the region.")],
    endx: Annotated[int, typer.Argument(help="X coordinate of the bottom-right corner of the region.")],
    endy: Annotated[int, typer.Argument(help="Y coordinate of the bottom-right corner of the region.")],
    get_temp_flag: Annotated[int, Literal[0, 1, 2], typer.Argument(help="0: Disable measurement, 1: Measure once, " \
                                                                        "2: Continuous measurement (5hz).")],
):
    """Get the temperature in a specific rectangular region in the video stream."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("get_temp_global")
def zt30_get_temp_global(
    get_temp_flag: Annotated[int, Literal[0, 1, 2], typer.Argument(help="0: Disable measurement, 1: Measure once, " \
                                                                        "2: Continuous measurement (5hz).")],
):
    """Get the temperature across the entire video stream."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("laser_distance")
def zt30_laser_distance():
    """Measure the distance using the laser rangefinder."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("zoom_range")
def zt30_zoom_range():
    """Get the zoom range of the camera."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("laser_lat_lon")
def zt30_laser_lat_lon():
    """Get the latitude and longitude using the laser rangefinder."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("zoom_mult")
def zt30_zoom_mult():
    """Get the zoom multiplication factor of the camera."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("gimbal_mode")
def zt30_gimbal_mode():
    """Get the current gimbal mode."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("thermal_palette")
def zt30_thermal_palette():
    """Get the current thermal palette."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("set_thermal_palette")
def zt30_set_thermal_palette(
    palette: Annotated[int, typer.Argument(min=0, max=11, help="Thermal palette index (0-11). See docs for details.")],
):
    """Set the thermal palette."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("cam_enc_param")
def zt30_cam_enc_param(
    req_stream_type: Annotated[int, typer.Argument(min=0, max=2, help="0: Record Stream, 1: Main Stream, 2: Sub Stream.")],
):
    """Get the camera encoding parameters."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("set_cam_enc_params")
def zt30_set_cam_enc_params(
    stream_type: Annotated[int, typer.Argument(min=0, max=2, help="0: Record Stream, 1: Main Stream, 2: Sub Stream.")],
    enc_type: Annotated[int, Literal[1, 2, 3], typer.Argument(help="1: H.264, 2: H.265.")],
    width: Annotated[int, typer.Argument(help="Width of the video stream.")],
    height: Annotated[int, typer.Argument(help="Height of the video stream.")],
    bitrate: Annotated[int, typer.Argument(help="Bitrate of the video stream in Kbps.")],
):
    """Set the camera encoding parameters."""
    loguru.logger.warning("Not implemented yet.")

# TODO: Look into 0x22: Send Vehicle Attitude Data to Gimbal
# TODO: Look into 0x24: Request Flight Controller to Send Data Stream to Gimbal
# TODO: Look into 0x25: Request Gimbal to Send Data Stream

@zt30_app.command("gimbal_enc_angle")
def zt30_gimbal_enc_angle():
    """Get the gimbal's encoder angles."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("gimbal_volt_data")
def zt30_gimbal_volt_data():
    """Get the gimbal's voltage data."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("set_utc_time")
def zt30_set_utc_time(
    timestamp: Annotated[int, typer.Argument(help="UNIX epoch time (us).")],
):
    """Set the UTC time."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("laser_status")
def zt30_laser_status():
    """Get the status of the laser range finder."""
    with ZT30(ip=DEFAULT_IP, port=DEFAULT_PORT) as zt30:
        status = zt30.get_laser_status() 
        if status is not None:
            loguru.logger.info("=== Laser Range Finder Status ===")
            loguru.logger.info(f"Status: {status} ({'Active' if status == 1 else 'Inactive'})")
        else:
            loguru.logger.error("Failed to retrieve laser range finder status.")

@zt30_app.command("set_laser_state")
def zt30_set_laser_state(
    state: Annotated[int, Literal[0, 1], typer.Argument(help="1: Enable, 0: Disable.")],
):
    """Set the state of the laser range finder (1 for enable, 0 for disable)."""
    with ZT30(ip=DEFAULT_IP, port=DEFAULT_PORT) as zt30:
        status = zt30.set_laser_state(enabled=state)
        if status is not None:
            loguru.logger.info("=== Set Laser State ===")
            loguru.logger.info(f"Status: {status} ({'Success' if status == 1 else 'Failure'})")
        else:
            loguru.logger.error("Failed to set laser state.")

@zt30_app.command("thermal_gain_mode")
def zt30_thermal_gain_mode():
    """Get the thermal gain mode."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("set_thermal_gain_mode")
def zt30_set_thermal_gain_mode(
    Ir_gain: Annotated[int, Literal[0, 1], typer.Argument(help="0: Low Gain, 1: High Gain.")],
):
    """Set the thermal gain mode."""
    loguru.logger.warning("Not implemented yet.")

# TODO: Look into 0x3E: Send Raw GPS Data to Gimbal

@zt30_app.command("format_sd_card")
def zt30_format_sd_card():
    """Format the SD card in the SIYI ZT30 camera."""
    with ZT30(ip=DEFAULT_IP, port=DEFAULT_PORT) as zt30:
        status = zt30.format_sd_card()
        if status is not None:
            loguru.logger.info("=== Format SD Card ===")
            loguru.logger.info(f"Status: {status} ({'Success' if status == 1 else 'Failure'})")
        else:
            loguru.logger.error("Failed to format SD card.")

@zt30_app.command("ai_mode")
def zt30_ai_mode():
    """Get the AI mode."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("update_thermal_shutter")
def zt30_update_thermal_shutter():
    """Update the thermal shutter."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("weak_control_status")
def zt30_weak_control_status():
    """Get the weak control status."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("set_gimbal_weak_control")
def zt30_set_gimbal_weak_control(
    weak_mode: Annotated[int, Literal[0, 1], typer.Argument(help="0: Disable, 1: Enable")],
):
    """Set the gimbal weak control state."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("soft_reboot")
def zt30_soft_reboot(
    camera_reboot: Annotated[int, Literal[0, 1], typer.Argument(help="0: No action, 1: Reboot camera.")],
    gimbal_reboot: Annotated[int, Literal[0, 1], typer.Argument(help="0: No action, 1: Reboot gimbal.")],
):
    """Soft reboot the camera and/or gimbal."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("ip_addr")
def zt30_ip_addr():
    """Get the IP address of the camera."""
    loguru.logger.warning("Not implemented yet.")

@zt30_app.command("set_ip_addr")
def zt30_set_ip_addr(
    ip: Annotated[str, typer.Argument(help="IP address.")],
    mask: Annotated[str, typer.Argument(help="Subnet mask.")],
    gateway: Annotated[str, typer.Argument(help="Gateway.")],
):
    """Set the IP address of the camera."""
    loguru.logger.warning("Not implemented yet.")

if __name__ == "__main__":
    app()
