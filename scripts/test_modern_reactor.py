"""Check the declared modern-only Maven reactor without contacting repositories."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {"m": "http://maven.apache.org/POM/4.0.0"}
MODERN = ("abstraction", "V26_2", "V26_3", "common")


class ModernReactorTest(unittest.TestCase):
    def test_only_modern_modules_are_active(self):
        model = ET.parse(ROOT / "pom.xml")
        self.assertEqual(MODERN, tuple(m.text for m in model.findall("m:modules/m:module", NS)))

    def test_common_shades_only_modern_adapters(self):
        model = ET.parse(ROOT / "common/pom.xml")
        adapters = [a.text for a in model.findall("m:dependencies/m:dependency/m:artifactId", NS)
                    if a.text.startswith(("InteractiveChat-V", "InteractiveChatDiscordSrvAddon-V"))]
        self.assertEqual(2, len(adapters))
        self.assertEqual({"V26_2", "V26_3"}, {a.rsplit("-", 1)[-1] for a in adapters})

    def test_supported_modules_use_java_25_and_modern_minecraft(self):
        for module in MODERN:
            model = ET.parse(ROOT / module / "pom.xml")
            for dependency in model.findall("m:dependencies/m:dependency", NS):
                artifact = dependency.findtext("m:artifactId", namespaces=NS)
                if artifact in ("spigot-api", "craftbukkit", "paper-api"):
                    version = dependency.findtext("m:version", namespaces=NS)
                    self.assertTrue(version.startswith(("26.2", "26.3")), (module, artifact, version))
            for plugin in model.findall("m:build/m:plugins/m:plugin", NS):
                if plugin.findtext("m:artifactId", namespaces=NS) == "maven-compiler-plugin":
                    self.assertEqual("25", plugin.findtext("m:configuration/m:source", namespaces=NS))
                    self.assertEqual("25", plugin.findtext("m:configuration/m:target", namespaces=NS))

    def test_plugin_descriptor_minimum(self):
        self.assertIn("api-version: '26.2'", (ROOT / "common/src/main/resources/plugin.yml").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
