[app]
title = Cucumber VS Tomato
package.name = cucumbertomato
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,wav,mp3,ogg
icon.filename = %(source.dir)s/icon.png
version = 0.1
requirements = python3,pygame
orientation = landscape
fullscreen = 1
android.archs = arm64-v8a
android.allow_backup = True
android.accept_sdk_license = True
p4a.branch = develop

[buildozer]
log_level = 1
warn_on_root = 1
