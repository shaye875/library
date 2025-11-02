class Logger:
    log = {}
    @staticmethod
    def log_action(action_type,details):
        Logger.log[action_type] = details
        return Logger.log
