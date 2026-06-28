# ruff: noqa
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
from enum import Enum

import google.auth
from pydantic import BaseModel
from google.adk.agents import LlmAgent
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.workflow import Workflow, FunctionNode
from google.genai import types

from app.app_utils.tools import read_file, write_file, append_file, list_directory
from app.app_utils.prompts import (
    get_intake_classifier_instruction,
    get_learning_instruction,
    get_session_instruction,
    get_advisor_instruction,
    get_journal_instruction,
    get_therapy_instruction,
    get_chat_instruction,
)

_, project_id = google.auth.default()
os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"

class AgentMode(str, Enum):
    LEARNING = "learning"
    SESSION = "session"
    DILEMMA = "dilemma"
    JOURNAL = "journal"
    THERAPY = "therapy"
    CHAT = "chat"

class IntakeClassification(BaseModel):
    mode: AgentMode

def create_gemini_model():
    return Gemini(
        model="gemini-flash-latest",
        retry_options=types.HttpRetryOptions(attempts=3),
    )

intake_classifier = LlmAgent(
    name="intake_classifier",
    model=create_gemini_model(),
    instruction=get_intake_classifier_instruction(),
    output_schema=IntakeClassification,
)

learning_node = LlmAgent(
    name="learning_node",
    model=create_gemini_model(),
    instruction=get_learning_instruction(),
    tools=[read_file, write_file, append_file, list_directory],
)

session_node = LlmAgent(
    name="session_node",
    model=create_gemini_model(),
    instruction=get_session_instruction(),
    tools=[read_file, write_file, append_file, list_directory],
)

advisor_node = LlmAgent(
    name="advisor_node",
    model=create_gemini_model(),
    instruction=get_advisor_instruction(),
    tools=[read_file, write_file, append_file, list_directory],
)

journal_node = LlmAgent(
    name="journal_node",
    model=create_gemini_model(),
    instruction=get_journal_instruction(),
    tools=[read_file, write_file, append_file, list_directory],
)

therapy_node = LlmAgent(
    name="therapy_node",
    model=create_gemini_model(),
    instruction=get_therapy_instruction(),
    tools=[read_file, write_file, append_file, list_directory],
)

chat_node = LlmAgent(
    name="chat_node",
    model=create_gemini_model(),
    instruction=get_chat_instruction(),
    tools=[read_file, write_file, append_file, list_directory],
)

def route_request(context):
    last_event = context.events[-1]
    classification = last_event.content.parts[0].text
    # Check the structured output enum text
    if AgentMode.LEARNING.value in classification.lower():
        return "learning_node"
    if AgentMode.SESSION.value in classification.lower():
        return "session_node"
    if AgentMode.DILEMMA.value in classification.lower():
        return "advisor_node"
    if AgentMode.JOURNAL.value in classification.lower():
        return "journal_node"
    if AgentMode.THERAPY.value in classification.lower():
        return "therapy_node"
    return "chat_node"

router_node = FunctionNode(
    name="router",
    func=route_request,
)

root_agent = Workflow(
    name="psychotherapy_workflow",
    edges=[
        ('START', intake_classifier),
        (intake_classifier, router_node),
        (router_node, {
            "learning_node": learning_node,
            "session_node": session_node,
            "advisor_node": advisor_node,
            "journal_node": journal_node,
            "therapy_node": therapy_node,
            "chat_node": chat_node,
        }),
    ]
)

app = App(
    root_agent=root_agent,
    name="app",
)
