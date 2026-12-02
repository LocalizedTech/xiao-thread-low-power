from esphome.components.zephyr import (
    zephyr_add_prj_conf,
    zephyr_add_prj_conf_min,
    zephyr_data,
)
from esphome.components.zephyr.const import KEY_BOARD, KEY_OVERLAY
import esphome.config_validation as cv
from esphome.const import KEY_CORE, KEY_FRAMEWORK_VERSION
from esphome.core import CORE, coroutine_with_priority
from esphome.coroutine import CoroPriority

DEPENDENCIES = ["nrf52", "ota"]
CONFIG_SCHEMA = cv.Schema({})


@coroutine_with_priority(CoroPriority.WORKAROUNDS)
async def to_code(config):
    data = zephyr_data()
    framework_version = CORE.data[KEY_CORE][KEY_FRAMEWORK_VERSION]
    if data[KEY_BOARD] != "xiao_ble" or framework_version != cv.Version(2, 9, 2):
        raise cv.Invalid("xiao_thread_ota requires xiao_ble and SDK 2.9.2")

    overlays = data[KEY_OVERLAY]
    if "mcuboot" not in overlays:
        raise cv.Invalid("xiao_thread_ota requires the second-stage MCUboot overlay")

    # SDK 2.9.2 gives the UDP SMP listener only 512 bytes. Use Zephyr's newer
    # 1024-byte default (1c756cbef501) to avoid a stack fault during OTA.
    zephyr_add_prj_conf_min("MCUMGR_TRANSPORT_UDP_STACK_SIZE", 1024)
    # Keep the faulting thread's name in retained crash logs.
    zephyr_add_prj_conf("THREAD_NAME", True)

    # MCUboot's UARTE handoff can leave the peripheral drawing idle current.
    # Disable serial only in MCUboot to keep factory USB recovery and Thread OTA available.
    zephyr_add_prj_conf("SERIAL", False, image="mcuboot")

    # MCUmgr generates this deletion for Adafruit layouts, but the XIAO DTS
    # in SDK 2.9.2 has no such label. Patch both overlays after OTA codegen.
    for image in ("", "mcuboot"):
        overlays[image] = overlays[image].replace("/delete-node/ &reserved_partition_0;", "")
