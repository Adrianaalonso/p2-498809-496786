from constraint import *
import sys

class CSP:
    def __init__(self, input):
        self.input = input
        self.problem = Problem()
        self.variables = []
        self.domains = {}
        self.constraints = []
        self.createVariables()
        self.createDomains()
        self.createConstraints()
        self.addVariables()
        self.addDomains()
        self.addConstraints()
        self.solution = self.problem.getSolution()
