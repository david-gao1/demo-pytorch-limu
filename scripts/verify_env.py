import platform
import sys


def main():
    print("python:", sys.version.replace("\n", " "))
    print("platform:", platform.platform())

    try:
        import torch
    except Exception as e:
        print("torch_import_error:", type(e).__name__, str(e))
        raise

    print("torch:", torch.__version__)
    print("cuda_available:", torch.cuda.is_available())
    if torch.cuda.is_available():
        print("cuda_device_count:", torch.cuda.device_count())
        print("cuda_device_name_0:", torch.cuda.get_device_name(0))
    print("mps_available:", hasattr(torch.backends, "mps") and torch.backends.mps.is_available())

    x = torch.arange(12, dtype=torch.float32, requires_grad=True).reshape(3, 4)
    y = (x @ x.T).sum()
    y.backward()
    grad_ok = x.grad is not None and x.grad.shape == x.shape
    print("tensor_ok:", x.shape, "grad_ok:", bool(grad_ok), "loss:", float(y.detach()))

    try:
        import torchvision

        print("torchvision:", torchvision.__version__)
    except Exception as e:
        print("torchvision_import_error:", type(e).__name__, str(e))

    print("ok")


if __name__ == "__main__":
    main()
