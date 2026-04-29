def test_import():
    import nyarc
    assert nyarc.__version__ == "1.3.2"

def test_version():
    try:
        import nyarc
        v = nyarc.version()
        assert "Nyarc" in v
    except FileNotFoundError:
        pass  # nyarc binary not installed
