class PaidMediaDatabaseAdapter:
    """Future interface for Muck Rack/Cision/Meltwater/Propel exports or APIs."""
    provider_name = "paid_stub"
    def search(self, *args, **kwargs):
        raise NotImplementedError("Paid integrations are intentionally not required for the MVP.")
