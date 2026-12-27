
[app]
title = Zholo
package.name = zholo
package.domain = ca.zholo
source.dir = .
source.include_exts = py,kv,png,jpg,atlas
version = 0.1
requirements = python3==3.13.11,hostpython3==3.13.11,kivy
orientation = portrait
fullscreen = 0
android.permissions = CAMERA,INTERNET
android.api = 35
android.build_tools_version = 35.0.0
android.minapi = 23
android.archs = arm64-v8a
android.skip_update = False
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
