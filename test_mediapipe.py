try:
    import mediapipe as mp
    print("✅ Mediapipe is installed and working!")
    print("Mediapipe version:", mp.__version__)
except ImportError:
    print("❌ Mediapipe is NOT installed in this environment.")
