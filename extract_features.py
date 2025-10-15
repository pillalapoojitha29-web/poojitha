# src/extract_features.py
import os
from androguard.misc import AnalyzeAPK

def extract_features_for_model(apk_path):
    try:
        print(f"🔍 Extracting features from: {apk_path}")
        a, d, dx = AnalyzeAPK(apk_path)
    except Exception as e:
        print(f"❌ Failed to parse {apk_path}: {e}")
        return None

    try:
        features = {}

        # ✅ Feature 1: Permissions count
        permissions = a.get_permissions() or []
        features["permissions_count"] = len(permissions)

        # ✅ Feature 2: Activities count
        features["activities_count"] = len(a.get_activities() or [])

        # ✅ Feature 3: Services count
        features["services_count"] = len(a.get_services() or [])

        # ✅ Feature 4: Receivers count
        features["receivers_count"] = len(a.get_receivers() or [])

        # ✅ Feature 5: Providers count
        features["providers_count"] = len(a.get_providers() or [])

        # ✅ Feature 6: Dangerous permissions count
        dangerous_list = [
            "READ_SMS", "SEND_SMS", "RECEIVE_SMS",
            "READ_CONTACTS", "WRITE_CONTACTS", "RECORD_AUDIO",
            "ACCESS_FINE_LOCATION", "READ_CALL_LOG"
        ]
        features["dangerous_permissions_count"] = sum(
            1 for p in permissions if any(dp in p for dp in dangerous_list)
        )

        # ✅ Feature 7: Number of strings in code
        strings = []
        try:
            for dvm in d:
                strings.extend(dvm.get_strings())
        except Exception:
            pass
        features["number_of_strings"] = len(strings)

        # ✅ Feature 8: Package name length
        pkg = a.get_package()
        features["package_name_length"] = len(pkg) if pkg else 0

        # ✅ Feature 9: Has network permission (1 or 0)
        features["has_network_permission"] = int(
            any("INTERNET" in p or "ACCESS_NETWORK_STATE" in p for p in permissions)
        )

        print("✅ Feature extraction completed successfully!")
        return [
            features["permissions_count"],
            features["activities_count"],
            features["services_count"],
            features["receivers_count"],
            features["providers_count"],
            features["dangerous_permissions_count"],
            features["number_of_strings"],
            features["package_name_length"],
            features["has_network_permission"]
        ]

    except Exception as e:
        print(f"⚠️ Feature extraction failed: {e}")
        return None