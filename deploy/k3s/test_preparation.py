import pathlib
import unittest

import yaml


class PreparationTest(unittest.TestCase):
    def test_one_nginx_worker_fits_small_pod(self):
        dockerfile = (pathlib.Path(__file__).parent / "Dockerfile").read_text()
        self.assertIn("worker_processes  1;", dockerfile)

    def test_nginx_preserves_utf8_charset(self):
        config = (pathlib.Path(__file__).parent / "nginx.conf").read_text()
        self.assertIn("charset utf-8;", config)

    def test_dormant_static_site(self):
        path = pathlib.Path(__file__).parent / "site.yaml"
        objects = {item["kind"]: item for item in yaml.safe_load_all(path.read_text())}
        self.assertEqual(objects["Deployment"]["spec"]["replicas"], 0)
        pod = objects["Deployment"]["spec"]["template"]["spec"]
        self.assertTrue(pod["securityContext"]["runAsNonRoot"])
        self.assertEqual(pod["securityContext"]["seccompProfile"]["type"], "RuntimeDefault")
        self.assertFalse(pod["containers"][0]["securityContext"]["allowPrivilegeEscalation"])
        self.assertIn("ALL", pod["containers"][0]["securityContext"]["capabilities"]["drop"])
        self.assertEqual(objects["InterceptorRoute"]["spec"]["rules"][0]["hosts"], ["chemistry.bezrabotnyi.com"])
        scale = objects["ScaledObject"]["spec"]
        self.assertEqual((scale["minReplicaCount"], scale["cooldownPeriod"]), (0, 900))
        self.assertEqual(scale["triggers"][0]["metadata"]["interceptorRoute"], "chemistry-site")
        self.assertNotIn("Ingress", objects)


if __name__ == "__main__":
    unittest.main()
