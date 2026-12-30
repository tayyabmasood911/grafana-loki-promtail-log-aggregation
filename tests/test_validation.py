import json
import os
import unittest
import yaml


class TestLokiLogAggregationStack(unittest.TestCase):
    def test_core_files_exist(self):
        required = [
            "README.md",
            "Makefile",
            "docker-compose.yml",
            "loki-config.yaml",
            "promtail-config.yaml",
            "rules/loki-alerts.yaml",
            ".github/workflows/ci.yml",
            "config/production.env.example",
            "grafana/provisioning/datasources/loki.yml",
            "grafana/provisioning/dashboards/dashboards.yml",
            "grafana/provisioning/dashboards/loki-logs-starter.json",
            "k8s/loki-configmap.yaml",
            "k8s/loki-statefulset.yaml",
            "k8s/loki-service.yaml",
            "k8s/promtail-daemonset.yaml",
        ]
        for path in required:
            self.assertTrue(os.path.exists(path), f"{path} must be present")

    def test_grafana_datasource_points_to_loki(self):
        with open("grafana/provisioning/datasources/loki.yml", "r", encoding="utf-8") as fh:
            cfg = yaml.safe_load(fh)
        ds = cfg["datasources"][0]
        self.assertEqual(ds["type"], "loki")
        self.assertEqual(ds["url"], "http://loki:3100")

    def test_docker_compose_mounts_grafana_provisioning(self):
        with open("docker-compose.yml", "r", encoding="utf-8") as fh:
            compose = yaml.safe_load(fh)
        volumes = " ".join(compose["services"]["grafana"].get("volumes", []))
        self.assertIn("grafana/provisioning:/etc/grafana/provisioning", volumes)

    def test_starter_dashboard_json_valid(self):
        with open("grafana/provisioning/dashboards/loki-logs-starter.json", "r", encoding="utf-8") as fh:
            dash = json.load(fh)
        self.assertIn("panels", dash)
        self.assertGreaterEqual(len(dash["panels"]), 1)

    def test_k8s_manifests_valid_yaml(self):
        for fname in [
            "loki-configmap.yaml",
            "loki-statefulset.yaml",
            "loki-service.yaml",
            "promtail-daemonset.yaml",
        ]:
            with open(os.path.join("k8s", fname), "r", encoding="utf-8") as fh:
                doc = yaml.safe_load(fh)
            self.assertIn("apiVersion", doc)
            self.assertIn("kind", doc)


if __name__ == "__main__":
    unittest.main()
