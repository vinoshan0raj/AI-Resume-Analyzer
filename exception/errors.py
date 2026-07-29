class ResumeAnalyzerError(Exception):
    pass


class EmptyResumeError(ResumeAnalyzerError):
    pass


class GeminiError(ResumeAnalyzerError):
    pass