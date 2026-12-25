
import torch


class LatentGrouperNode:

    @classmethod
    def INPUT_TYPES(cls):
        required = {
            "latent": ("LATENT",),
        }

        # One checkbox for each of the 64 latent channels.
        # All are enabled by default, so the node initially
        # behaves as a pass-through.
        for channel in range(64):
            required[f"keep_channel_{channel + 1:02d}"] = (
                "BOOLEAN",
                {"default": True},
            )

        return {"required": required}

    RETURN_TYPES = ("LATENT",)
    RETURN_NAMES = ("latent",)

    FUNCTION = "createGroups"
    CATEGORY = "SBCODE/ACE-Step"

    def createGroups(self, latent, **kwargs):

        samples = latent["samples"]

        if not isinstance(samples, torch.Tensor):
            raise TypeError(
                "Latent samples must be a PyTorch tensor."
            )

        if samples.ndim < 2:
            raise ValueError(
                f"Unexpected latent dimensions: {samples.shape}"
            )

        # Detect the channel dimension.
        # ACE-Step commonly uses [B, 64, T].
        if samples.shape[1] == 64:
            channel_dim = 1

        # Also support [B, T, 64].
        elif samples.shape[-1] == 64:
            channel_dim = samples.ndim - 1

        else:
            raise ValueError(
                "Could not find a 64-channel dimension. "
                f"Received latent shape: {tuple(samples.shape)}"
            )

        # Build the channel selection mask.
        selected_channels = [
            kwargs.get(f"keep_channel_{i + 1:02d}", True)
            for i in range(64)
        ]

        mask_shape = [1] * samples.ndim
        mask_shape[channel_dim] = 64

        mask = torch.tensor(
            selected_channels,
            device=samples.device,
            dtype=samples.dtype,
        ).reshape(mask_shape)

        # Multiply the latent by the mask.
        # Selected channels remain unchanged.
        # Unselected channels become zero.
        output_samples = samples * mask

        # Preserve all other latent metadata.
        output_latent = latent.copy()
        output_latent["samples"] = output_samples

        return (output_latent,)


NODE_CLASS_MAPPINGS = {
    "LatentGrouperNode": LatentGrouperNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "LatentGrouperNode": "ACE-Step 1.5 Latent Grouper"
}
