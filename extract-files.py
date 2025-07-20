#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/xiaomi/rodin',
    'hardware/mediatek',
    'hardware/xiaomi',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}-{partition}' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    ('vendor.mediatek.hardware.videotelephony-V1-ndk',
     'vendor.xiaomi.hw.touchfeature-V1-ndk'): lib_fixup_vendor_suffix,
}


blob_fixups: blob_fixups_user_type = {
    'system_ext/lib64/libimsma.so': blob_fixup()
        .replace_needed('libsink.so', 'libsink-mtk.so'),

    'system_ext/lib64/libsink-mtk.so': blob_fixup()
        .add_needed('libaudioclient_shim.so'),

    'odm/bin/hw/vendor.xiaomi.sensor.citsensorservice.aidl': blob_fixup()
        .add_needed('libui_shim.so'),

    'vendor/lib64/c2.dolby.client.so': blob_fixup()
        .add_needed('libshim_codec2_hidl.so'),

    'vendor/lib64/hw/audio.primary.mediatek.so': blob_fixup()
        .replace_needed('android.hardware.audio.common-V1-ndk.so', 'android.hardware.audio.common-V2-ndk.so')
        .replace_needed('libalsautils.so', 'libalsautils-v34.so'),

    ('vendor/lib64/mt6899/lib3a.ae.stat.so',
     'vendor/lib64/libarmnn_ndk.mtk.vndk.so'): blob_fixup()
        .add_needed('liblog.so'),

    'vendor/lib64/vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so': blob_fixup()
        .replace_needed('android.hardware.audio.common-V1-ndk.so', 'android.hardware.audio.common-V2-ndk.so'),

    ('vendor/bin/hw/mt6899/android.hardware.graphics.allocator-V2-service-mediatek.mt6899',
     'vendor/lib64/egl/mt6899/libGLES_mali.so',
     'vendor/lib64/hw/mt6899/android.hardware.graphics.allocator-V2-mediatek.so',
     'vendor/lib64/hw/mt6899/android.hardware.graphics.mapper@4.0-impl-mediatek.so',
     'vendor/lib64/hw/mt6899/mapper.mediatek.so',
     'vendor/lib64/libaimemc.so',
     'vendor/lib64/libcodec2_fsr.so',
     'vendor/lib64/libcodec2_vpp_AIMEMC_plugin.so',
     'vendor/lib64/libcodec2_vpp_AISR_plugin.so',
     'vendor/lib64/vendor.mediatek.hardware.camera.isphal-V1-ndk.so',
     'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V2-ndk.so',
     'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V4-ndk.so',
     'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V6-ndk.so', 'vendor/lib64/libgpud.so', 'odm/lib64/hw/displayfeature.default.so', 'vendor/lib64/hw/mt6899/vendor.mediatek.hardware.pq_aidl-impl.so', 'vendor/lib64/libmtkcam_grallocutils_aidlv2helper.so', 'vendor/lib64/mt6899/libmtkcam_grallocutils.so'): blob_fixup()
        .replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V6-ndk.so'),

    ('odm/lib64/libmt_mitee.so',
     'vendor/bin/hw/android.hardware.security.keymint@3.0-service.mitee'): blob_fixup()
        .replace_needed('android.hardware.security.keymint-V3-ndk.so', 'android.hardware.security.keymint-V4-ndk.so'),

    ('vendor/lib64/mt6899/libpqconfig.so', 'odm/bin/hw/vendor.xiaomi.hw.touchfeature-service', 'vendor/bin/mnld', 'odm/lib64/libmiSensorCtrl.so', 'odm/lib64/libflatmode.so', 'odm/lib64/libcolortempmode.so', 'odm/lib64/libpaperMode.so', 'odm/lib64/libtruetone.so', 'odm/lib64/libsdr2hdr.so', 'odm/lib64/libmiBrightness.so', 'odm/bin/hw/vendor.xiaomi.sensor.citsensorservice.aidl', 'odm/lib64/libhistprocess.so', 'odm/lib64/libdither.so', 'odm/lib64/libadaptivehdr.so', 'odm/lib64/libsre.so', 'odm/lib64/librhytheyecare.so', 'odm/lib64/libvideomode.so', 'vendor/lib64/mt6899/libaalservice.so', 'odm/lib64/hw/displayfeature.default.so'): blob_fixup()
        .replace_needed('android.hardware.sensors-V2-ndk.so', 'android.hardware.sensors-V3-ndk.so'),

    ('vendor/lib64/mt6899/libneuralnetworks_sl_driver_mtk_prebuilt.so', 'vendor/lib64/mt6899/libneuron_adapter_mgvi.so', 'odm/lib64/libwa_widelens_undistort.so', 'odm/lib64/libarcsoft_beautyshot.so'): blob_fixup()
        .clear_symbol_version('AHardwareBuffer_allocate')
        .clear_symbol_version('AHardwareBuffer_createFromHandle')
        .clear_symbol_version('AHardwareBuffer_describe')
        .clear_symbol_version('AHardwareBuffer_getNativeHandle')
        .clear_symbol_version('AHardwareBuffer_lock')
        .clear_symbol_version('AHardwareBuffer_lockPlanes')
        .clear_symbol_version('AHardwareBuffer_release')
        .clear_symbol_version('AHardwareBuffer_unlock'),
        
    ('vendor/lib64/libcameraopt.so', 'vendor/lib64/mt6899/libmtkcam_taskmgr.so'): blob_fixup()
          .add_needed('libprocessgroup_shim.so'),
             
           ('odm/lib64/camera/plugins/capture/com.xiaomi.plugin.jpegrAggr.so',
     'odm/lib64/camera/plugins/capture/com.xiaomi.plugin.gainmap.so'): blob_fixup()
        .replace_needed('libultrahdr.so', 'libultrahdr_rafi.so'),
        
        'vendor/lib64/libultrahdr_rafi.so': blob_fixup()
        .replace_needed('libjpegdecoder.so', 'libjpegdecoder_rafi.so')
                .replace_needed('libjpegencoder.so', 'libjpegencoder_rafi.so'),
                
                           ('vendor/bin/hw/android.hardware.audio.service-aidl.mediatek',
     'vendor/lib64/android.hardware.audio.core-impl-mediatek.so', 'vendor/lib64/hw/android.hardware.soundtrigger3-impl.so', 'vendor/lib64/libmisoundfx_mtk_aidl_ext.so', 'vendor/lib64/libswspatializer_mtk_aidl_ext.so', 'vendor/lib64/soundfx/libspatializermtkaidl.so', 'vendor/lib64/soundfx/libswdapaidl.so', 'vendor/lib64/soundfx/libswgamedapaidl.so', 'vendor/lib64/soundfx/libswspatializeraidl.so'): blob_fixup()
        .replace_needed('libaudio_aidl_conversion_common_ndk.so', 'libaudio_aidl_conversion_common_ndk_mtk.so'),
                
}  # fmt: skip

module = ExtractUtilsModule(
    'rodin',
    'xiaomi',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
    add_firmware_proprietary_file=True,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
