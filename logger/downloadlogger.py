import sys

class Logger:
	"""
	Class that implements a logger for the actions of this tool.
	"""
	def __init__(self, verbose, logto = sys.stdout):
		"""
		Initializes this logger. The verbose argument can be set to 0 for no messages,
		1 for simple messages, and 2 for progress bars.

		:param verbose: integer denoting the amount of output to be logged.
		:param logto: buffer where messages are logged.
		"""
		self.verbose = verbose
		self.logto = logto

	def log_action(self, action):
		"""
		Logs an action.

		:param action: the message of the action to be logged.
		"""
		if self.verbose == 1 or self.verbose == 2:
			self.logto.write(action + ("\n" if not action.endswith("\n") else ""))

	def start_action(self, action, current_action_length = None):  # @UnusedVariable
		"""
		Logs the beginning of an action.

		:param action: the message of the action to be logged.
		:param current_action_length: unused, kept for interface compatibility.
		"""
		if self.verbose == 1 or self.verbose == 2:
			self.logto.write("\n" + action + "\n")

	def end_action(self):
		"""
		Logs the end of an action.
		"""
		if self.verbose == 1 or self.verbose == 2:
			self.logto.write("Done!\n")
