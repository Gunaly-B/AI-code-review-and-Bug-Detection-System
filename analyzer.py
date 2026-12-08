import ast
from dataclasses import dataclass, asdict

@dataclass
class Issue:
    severity: str
    title: str
    line: int
    description: str
    suggestion: str

def review_code(source):
    issues = []
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        msg = f'Syntax error on line {exc.lineno}: {exc.msg}'
        return {'issues': [], 'syntax_error': msg, 'summary': 'Fix syntax errors first.', 'report': msg}
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            if isinstance(node.right, ast.Constant) and node.right.value == 0:
                issues.append(Issue('Error', 'Division by zero', node.lineno, 'This expression divides by zero.', 'Check that the denominator is not zero.'))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'eval':
            issues.append(Issue('Error', 'Use of eval()', node.lineno, 'eval() can execute unsafe dynamic code.', 'Avoid eval(); use safer parsing or explicit allowed operations.'))
        if isinstance(node, ast.FunctionDef) and not ast.get_docstring(node):
            issues.append(Issue('Info', 'Missing function docstring', node.lineno, f'Function {node.name} has no docstring.', 'Add a short description of the function.'))
    for number, line in enumerate(source.splitlines(), 1):
        stripped = line.strip()
        if 'password' in stripped.lower() and '=' in stripped and ('\"' in stripped or "'" in stripped):
            issues.append(Issue('Error', 'Possible hardcoded password', number, 'A password-like variable contains a string literal.', 'Load secrets from environment variables.'))
        if stripped.startswith('except:'):
            issues.append(Issue('Warning', 'Bare except clause', number, 'A bare except can hide unexpected errors.', 'Catch specific exception types.'))
        if len(line) > 100:
            issues.append(Issue('Info', 'Long line', number, 'This line exceeds 100 characters.', 'Split the line or extract part into a variable.'))
    unique = []
    seen = set()
    for issue in issues:
        key = (issue.title, issue.line)
        if key not in seen:
            unique.append(issue)
            seen.add(key)
    counts = {level: sum(x.severity == level for x in unique) for level in ['Error', 'Warning', 'Info']}
    summary = f"Found {counts['Error']} error(s), {counts['Warning']} warning(s), and {counts['Info']} suggestion(s)."
    report = '# Code Review Report\n\n' + summary + '\n\n'
    for x in unique:
        report += f'## {x.severity}: {x.title}\n- Line: {x.line}\n- Finding: {x.description}\n- Suggestion: {x.suggestion}\n\n'
    if not unique:
        report += 'No issues detected by the included checks.\n'
    return {'issues': [asdict(x) for x in unique], 'syntax_error': None, 'summary': summary, 'report': report}
