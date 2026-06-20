import { useRef, useEffect } from "react";
import Editor from "@monaco-editor/react";

export default function CodeEditor({ content, language = "python", findings = [], highlightLine }) {
  const editorRef = useRef(null);
  const monacoRef = useRef(null);
  const decorationsRef = useRef([]);

  const handleMount = (editor, monaco) => {
    editorRef.current = editor;
    monacoRef.current = monaco;
    applyDecorations(editor, monaco, findings, highlightLine);
  };

  const applyDecorations = (editor, monaco, findingsList, line) => {
    const decorationLines = new Set(findingsList.map((f) => f.line));
    if (line) decorationLines.add(line);

    const newDecorations = [...decorationLines].map((lineNum) => ({
      range: new monaco.Range(lineNum, 1, lineNum, 1),
      options: {
        isWholeLine: true,
        className: lineNum === line ? "vuln-line-active" : "vuln-line",
        glyphMarginClassName: "vuln-glyph",
        linesDecorationsClassName: "vuln-line-decoration",
        overviewRuler: {
          color: lineNum === line ? "#ff4d4d" : "#ff4d4d88",
          position: monaco.editor.OverviewRulerLane.Left,
        },
      },
    }));

    decorationsRef.current = editor.deltaDecorations(decorationsRef.current, newDecorations);
  };

  useEffect(() => {
    if (editorRef.current && monacoRef.current) {
      applyDecorations(editorRef.current, monacoRef.current, findings, highlightLine);
      if (highlightLine) {
        editorRef.current.revealLineInCenter(highlightLine);
      }
    }
  }, [findings, highlightLine, content]);

  return (
    <>
      <style>{`
        .vuln-line { background: rgba(255, 77, 77, 0.18) !important; }
        .vuln-line-active { background: rgba(255, 77, 77, 0.35) !important; border-left: 3px solid #ff4d4d; }
        .vuln-glyph { background: #ff4d4d; border-radius: 50%; width: 8px !important; margin-left: 6px; }
      `}</style>
      <Editor
        height="100%"
        language={language}
        value={content || "# Select a file to view source code"}
        theme="vs-dark"
        onMount={handleMount}
        options={{
          readOnly: true,
          minimap: { enabled: true },
          fontSize: 13,
          fontFamily: "JetBrains Mono, Fira Code, monospace",
          lineNumbers: "on",
          glyphMargin: true,
          scrollBeyondLastLine: false,
          renderLineHighlight: "all",
          padding: { top: 12 },
          automaticLayout: true,
        }}
      />
    </>
  );
}
