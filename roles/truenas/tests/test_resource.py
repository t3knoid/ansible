import importlib.util
from pathlib import Path
import unittest
from unittest.mock import Mock


SPEC = importlib.util.spec_from_file_location(
    "truenas_api", Path(__file__).resolve().parents[1] / "library" / "truenas_api.py"
)
API = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(API)

LOCAL_ONLY = {"target": "group:name", "filters": [["local", "=", True]]}


class ResolveNamesTests(unittest.TestCase):
    def test_string_spec_is_unchanged(self):
        transport = Mock()
        transport.call.return_value = [{"name": "media", "id": 3}]
        data = {"groups": ["media"]}
        API.resolve_names(transport, data, {"groups": "group:name"})
        self.assertEqual(data["groups"], [3])
        self.assertEqual(transport.call.call_args.args, ("group.query", [["name", "in", ["media"]]]))

    def test_filters_are_added_to_the_query(self):
        transport = Mock()
        transport.call.return_value = [{"name": "magyartv", "id": 41}]
        data = {"group": "magyartv"}
        API.resolve_names(transport, data, {"group": LOCAL_ONLY})
        self.assertEqual(data["group"], 41)
        self.assertEqual(
            transport.call.call_args.args,
            ("group.query", [["name", "in", ["magyartv"]], ["local", "=", True]]),
        )

    def test_name_matching_two_objects_is_an_error(self):
        transport = Mock()
        transport.call.return_value = [{"name": "magyartv", "id": 41}, {"name": "magyartv", "id": 90001}]
        with self.assertRaisesRegex(API.MiddlewareError, "more than one object"):
            API.resolve_names(transport, {"group": "magyartv"}, {"group": "group:name"})

    def test_ids_are_left_alone(self):
        transport = Mock()
        data = {"groups": [5]}
        API.resolve_names(transport, data, {"groups": LOCAL_ONLY})
        self.assertEqual(data["groups"], [5])
        transport.call.assert_not_called()

    def test_malformed_spec_is_rejected(self):
        for spec in ("group", {"target": "group:name", "filters": [["local", True]]}, {"filters": []}):
            with self.assertRaisesRegex(API.MiddlewareError, "name_to_id entry"):
                API.resolve_names(Mock(), {"group": "x"}, {"group": spec})


class LocalUserLookupTests(unittest.TestCase):
    def params(self, **overrides):
        params = dict(
            namespace="user", lookup={"username": "magyartv", "local": True}, config={"username": "magyartv"},
            state="present", id_key="id", create_only_keys=[], skip_compare_keys=[], sensitive_keys=[],
            send_sensitive_on_update=False, send_sensitive_when=[], name_to_id={}, no_create=False,
            query_options={}, delete_args=[], companion_keys={},
        )
        params.update(overrides)
        return params

    def test_local_flag_is_sent_as_a_query_filter(self):
        transport = Mock()
        transport.call.return_value = [{"id": 70, "username": "magyartv", "local": True}]
        module = Mock(params=self.params(), check_mode=True)
        result = API.run_resource(module, transport)
        self.assertEqual(result["action"], "none")
        self.assertEqual(
            transport.call.call_args.args,
            ("user.query", [["local", "=", True], ["username", "=", "magyartv"]]),
        )

    def test_unfiltered_lookup_still_refuses_duplicates(self):
        transport = Mock()
        transport.call.return_value = [{"id": 70}, {"id": 90070}]
        module = Mock(params=self.params(lookup={"username": "magyartv"}), check_mode=True)
        with self.assertRaisesRegex(API.MiddlewareError, "matched 2 objects"):
            API.run_resource(module, transport)


if __name__ == "__main__":
    unittest.main()
