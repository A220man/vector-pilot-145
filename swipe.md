# Instagram Reel Analysis

| "Tests for swipe.py bare filename handling." |
|  |
| import sys |
| import os |
| import tempfile |
|  |
| sys.path.insert(0 |  '/var/lib/alan-portfolio/workspaces/ryan/vector-pilot-145') |
|  |
| from scripts.swipe import main |
|  |
|  |
| def test_bare_filename_no_crash(): |
|     """Test that --out with bare filename doesn't crash.""" |
|     # Create a temporary TSV file |
|     with tempfile.NamedTemporaryFile(mode='w' |  suffix='.tsv' |  delete=False) as tmp: |
|         tmp.write("beat1\tvalue1\nbeat2\tvalue2\n") |
|         tmp_path = tmp.name |
|  |
|     try: |
|         # Use a bare filename (no directory) for --out |
|         import io |
|         from contextlib import redirect_stdout |
|  |
|         f = io.StringIO() |
|         # argv[0] is the script name |  argv[1:] are the args |
|         with redirect_stdout(f): |
|             main(["swipe.py" |  "--out" |  "swipe_bare_test.md" |  tmp_path]) |
|         output = f.getvalue() |
|         assert "Written swipe_bare_test.md" in output |  f"Expected success output |  got: {output}" |
|  |
|         # Verify the file was created |
|         assert os.path.exists("swipe_bare_test.md") |  "Output file should exist" |
|         with open("swipe_bare_test.md") as fh: |
|             content = fh.read() |
|         assert "# Instagram Reel Analysis" in content |  "Output should have header" |
|     finally: |
|         # Cleanup |
|         try: |
|             os.unlink(tmp_path) |
|         except OSError: |
|             pass |
|         try: |
|             os.unlink("swipe_bare_test.md") |
|         except OSError: |
|             pass |
|  |
|  |
| def test_with_directory_filename(): |
|     """Test that --out with directory path still works.""" |
|     with tempfile.NamedTemporaryFile(mode='w' |  suffix='.tsv' |  delete=False) as tmp: |
|         tmp.write("beat1\tvalue1\n") |
|         tmp_path = tmp.name |
|  |
|     try: |
|         import io |
|         from contextlib import redirect_stdout |
|  |
|         out_dir = tempfile.mkdtemp() |
|         out_path = os.path.join(out_dir |  "output.md") |
|  |
|         f = io.StringIO() |
|         with redirect_stdout(f): |
|             main(["swipe.py" |  "--out" |  out_path |  tmp_path]) |
|         output = f.getvalue() |
|         assert "Written " in output |  f"Expected success output |  got: {output}" |
|  |
|         assert os.path.exists(out_path) |  "Output file should exist in directory" |
|     finally: |
|         try: |
|             os.unlink(tmp_path) |
|         except OSError: |
|             pass |
|         import shutil |
|         try: |
|             shutil.rmtree(os.path.dirname(out_path) |  ignore_errors=True) |
|         except OSError: |
|             pass |
