# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import pytest
from app.app_utils.tools import read_file, write_file, append_file, list_directory, BASE_DIR

def test_file_tools(tmp_path):
    # Hack BASE_DIR for tests to prevent modifying actual files
    import app.app_utils.tools as tools
    original_base = tools.BASE_DIR
    tools.BASE_DIR = str(tmp_path)
    
    try:
        # Test writing
        res_write = write_file("test_dir/hello.txt", "Hello World")
        assert "Successfully wrote to" in res_write
        
        # Test reading
        res_read = read_file("test_dir/hello.txt")
        assert res_read == "Hello World"
        
        # Test appending
        res_append = append_file("test_dir/hello.txt", "Appended line")
        assert "Successfully appended to" in res_append
        
        # Test reading again
        res_read_2 = read_file("test_dir/hello.txt")
        assert res_read_2 == "Hello World\nAppended line"
        
        # Test list directory
        res_list = list_directory("test_dir")
        assert "hello.txt" in res_list
    finally:
        tools.BASE_DIR = original_base
