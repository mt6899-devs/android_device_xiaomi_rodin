/*
 * Copyright (C) 2023 Paranoid Android
 *
 * SPDX-License-Identifier: Apache-2.0
 */

package com.xiaomi.settings;

import android.content.BroadcastReceiver;
import android.content.ContentResolver;
import android.content.Context;
import android.content.Intent;
import android.database.ContentObserver;
import android.hardware.display.DisplayManager;
import android.os.Handler;
import android.os.IBinder;
import android.os.ServiceManager;
import android.os.Parcel;
import android.os.UserHandle;
import android.provider.Settings;
import android.util.Log;
import android.view.Display;
import android.view.Display.HdrCapabilities;

public class BootCompletedReceiver extends BroadcastReceiver {
    private static final String TAG = "XiaomiParts";
    private static final boolean DEBUG = true;
    private static final int DOUBLE_TAP_TO_WAKE_MODE = 14;


    @Override
    public void onReceive(final Context context, Intent intent) {
        if (!intent.getAction().equals(Intent.ACTION_BOOT_COMPLETED)) {
            return;
        }
        if (DEBUG)
            Log.d(TAG, "Received boot completed intent");

        // Override HDR types to enable Dolby Vision
        final DisplayManager displayManager = context.getSystemService(DisplayManager.class);
        displayManager.overrideHdrTypes(Display.DEFAULT_DISPLAY,
                new int[] {HdrCapabilities.HDR_TYPE_DOLBY_VISION, HdrCapabilities.HDR_TYPE_HDR10,
                        HdrCapabilities.HDR_TYPE_HLG, HdrCapabilities.HDR_TYPE_HDR10_PLUS});

        ContentObserver observer = new ContentObserver(new Handler()) {
            @Override
            public void onChange(boolean selfChange) {
                updateTapToWakeStatus(context);
            }
        };

        context.getContentResolver().registerContentObserver(
                Settings.Secure.getUriFor(Settings.Secure.DOUBLE_TAP_TO_WAKE), true, observer);

        updateTapToWakeStatus(context);
    }

    private void updateTapToWakeStatus(Context context) {
    final int TRANSACTION_setModeValue = 9; //    AIDL区画コード
    final String SERVICE_NAME = "vendor.xiaomi.hw.touchfeature.ITouchFeature/default";

    Parcel data = Parcel.obtain();
    Parcel reply = Parcel.obtain();

    try {
        // Servicemanagerから直接バインダーを取得する
        IBinder binder = ServiceManager.getService(SERVICE_NAME);
        if (binder == null) {
            Log.e(TAG, "Cannot get ITouchFeature service.");
            return;
        }

        // パラメータセット
        boolean enabled = Settings.Secure.getInt(
                context.getContentResolver(), Settings.Secure.DOUBLE_TAP_TO_WAKE, 0) == 1;

        int touchId = 0;
        int controlMode = DOUBLE_TAP_TO_WAKE_MODE; // ダブルタップで起動
        int modeValue = enabled ? 1 : 0;

        // AIDLトークン
        data.writeInterfaceToken("vendor.xiaomi.hw.touchfeature.ITouchFeature");

        // 3つの引数を持つパラメータの記述
        data.writeInt(touchId);
        data.writeInt(controlMode);
        data.writeInt(modeValue);

        // 手動送信
        binder.transact(TRANSACTION_setModeValue, data, reply, 0);

        // 荷物から返品を受け取る
        reply.readException(); // 重要！！！！！！！!
        int result = reply.readInt();

        if (result != 0) {
            Log.e(TAG, "[Parcel] TouchFeatureService returned error code: " + result);
        } else {
            Log.d(TAG, "[Parcel] Tap to Wake status updated successfully.");
        }

    } catch (Exception e) {
        Log.e(TAG, "[Parcel] Failed to update Tap to Wake status", e);
    } finally {
        data.recycle();
        reply.recycle();
    }
}
}
//  SIGN OFF RAFI 2025-6-6