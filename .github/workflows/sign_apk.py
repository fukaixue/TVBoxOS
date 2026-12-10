"""向 app/build.gradle 注入 signingConfig，确保 v1+v2 双签名（Android 6 需要 v1）。
在 TVBoxOSC 源码根目录下运行：python3 sign_apk.py [源码根目录]
"""
import sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
path = root + "/app/build.gradle"

inject = '''    signingConfigs {
        if (project.hasProperty("RELEASE_STORE_FILE")) {
            myConfig {
                storeFile file(RELEASE_STORE_FILE)
                storePassword RELEASE_STORE_PASSWORD
                keyAlias RELEASE_KEY_ALIAS
                keyPassword RELEASE_KEY_PASSWORD
                v1SigningEnabled true
                v2SigningEnabled true
                enableV1Signing true
                enableV2Signing true
            }
        }
    }
'''

cfg = '''            if (project.hasProperty("RELEASE_STORE_FILE")) {
                signingConfig signingConfigs.myConfig
            }
'''

s = open(path).read()
changed = False

if "signingConfigs {" not in s:
    s = s.replace("    defaultConfig {", inject + "    defaultConfig {", 1)
    changed = True

# 把签名引用插到 debug/release 块内部（紧跟在 "debug {"/"release {" 行之后）
if "signingConfig signingConfigs.myConfig" not in s:
    s = s.replace("        debug {\n", "        debug {\n" + cfg, 1)
    s = s.replace("        release {\n", "        release {\n" + cfg, 1)
    changed = True

open(path, "w").write(s)

ok = "signingConfigs {" in s and s.count("signingConfig signingConfigs.myConfig") >= 2
print("signing injected:", ok)
sys.exit(0 if ok else 1)
