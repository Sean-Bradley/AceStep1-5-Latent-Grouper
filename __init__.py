class LatentGrouperNode:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "latent": ("LATENT",),
            }
        }

    RETURN_TYPES = ("LATENT",)
    RETURN_NAMES = ("latent",)
    FUNCTION = "createGroups"
    CATEGORY = "SBCODE"

    def createGroups(self, latent):
        print("[LatentGroupsNode] Create latent groups")

        return (latent,)


NODE_CLASS_MAPPINGS = {"LatentGrouperNode": LatentGrouperNode}
NODE_DISPLAY_NAME_MAPPINGS = {"LatentGrouperNode": "AceStep 1.5 Latent Grouper"}
