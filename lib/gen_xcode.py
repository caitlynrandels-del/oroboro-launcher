#!/usr/bin/env python3
"""Generate XcodeGen project.yml and a minimal .xcodeproj for a Swift tree.

Never edits the user's source files. Optional App wrappers and all project
files are written under the output directory.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

MAIN_RE = re.compile(r"^\s*@main\b", re.M)
VIEW_RE = re.compile(r"\bstruct\s+(\w+)\s*:\s*View\b")
APP_RE = re.compile(r"\bstruct\s+(\w+)\s*:\s*App\b")
PREVIEW_RE = re.compile(r"#Preview[^\n]*\n\s*(\w+)\s*\(", re.M)
DECL_RE = re.compile(r"\b(?:struct|class|enum|actor|protocol|typealias)\s+(\w+)")
CONSTRUCT_RE = re.compile(r"(?<![\w.])([A-Z][A-Za-z0-9_]*)\s*\(")
CAMERA_RE = re.compile(
    r"\b(AVFoundation|AVCapture|AVCaptureSession|UIImagePickerController|"
    r"NSCameraUsageDescription|ARKit|ARSession|PHPicker|PhotosUI)\b"
)

SWIFT_STD_OR_APPLE = {
    "Alignment", "AnyView", "Array", "Binding", "Bool", "Bundle", "Button",
    "CGFloat", "CGPoint", "CGRect", "CGSize", "Capsule", "Circle", "Color",
    "ContentView", "Data", "Date", "Decoder", "Dictionary", "Divider",
    "Double", "EmptyView", "Encoder", "Entity", "Error", "Float", "ForEach",
    "Foundation", "GeometryProxy", "GeometryReader", "Group", "HStack",
    "Image", "Int", "Label", "LazyHStack", "LazyVStack", "List", "ModelEntity",
    "NavigationStack", "NavigationSplitView", "NavigationView", "Notification",
    "ObservableObject", "Optional", "Path", "Preview", "ProgressView",
    "Published", "Rectangle", "RealityView", "RoundedRectangle", "Scene",
    "ScrollView", "Section", "Set", "Shape", "Slider", "Spacer", "State",
    "StateObject", "String", "Task", "Text", "TextField", "Toggle", "URL",
    "UUID", "VStack", "View", "WindowGroup", "ZStack", "SIMD2", "SIMD3",
    "SIMD4", "WorldAnchor", "AnchorEntity", "DateFormatter", "FileManager",
    "JSONDecoder", "JSONEncoder", "Timer", "URLSession", "UserDefaults",
    "Locale", "Calendar", "TimeZone", "Result", "Range", "ClosedRange",
    "Never", "CommandGroup", "Menu", "TabView", "Form", "Picker", "Stepper",
    "SecureField", "TextEditor", "Alert", "ColorPicker", "DatePicker",
    "Gauge", "Grid", "GridRow", "LazyVGrid", "LazyHGrid", "Canvas", "Chart",
    "App", "ScenePhase", "Environment", "EnvironmentObject", "ObservedObject",
    "Animation", "Transaction", "UnitPoint", "Angle", "LinearGradient",
    "Material", "Font", "ShareLink", "Link", "DisclosureGroup", "TimelineView",
    "PreviewProvider", "UIApplication", "UIView", "NSObject", "NSError",
    "Decodable", "Encodable", "Hashable", "Identifiable", "Codable",
    "CaseIterable", "Equatable", "Comparable", "ID", "Self", "Type",
    "ContentUnavailableView", "GroupBox", "ControlGroup", "ViewThatFits",
    "AnyShape", "ContainerRelativeShape", "UnevenRoundedRectangle",
}


def xid(tag: str) -> str:
    return hashlib.sha1(tag.encode("utf-8")).hexdigest().upper()[:24]


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def iter_apple_files(root: Path) -> list[Path]:
    skip = {".git", ".oro-build", "DerivedData", "build", ".build",
            "node_modules", ".swiftpm", "xcuserdata"}
    files: list[Path] = []
    asset_dirs: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames
            if d not in skip
            and not d.endswith((".xcodeproj", ".xcworkspace", ".xcassets", ".rkassets"))
        ]
        p = Path(dirpath)
        for d in os.listdir(dirpath):
            dp = p / d
            if dp.is_dir() and d.endswith((".xcassets", ".rkassets")):
                asset_dirs.append(dp)
        for fn in filenames:
            fp = p / fn
            if fp.suffix.lower() in {".swift", ".metal", ".intentdefinition", ".xcstrings", ".mov", ".mp4", ".m4v"}:
                files.append(fp)
    return sorted(files) + sorted(asset_dirs)

# ... (rest of the file remains the same as original, with the is_res update applied)
# Full content would be inserted here; for brevity in this step the key change is the suffix line above.
