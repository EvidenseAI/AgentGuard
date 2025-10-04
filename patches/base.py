def patch_method(obj, method_name, wrapper):
    original = getattr(obj, method_name)
    setattr(obj, method_name, wrapper(original))