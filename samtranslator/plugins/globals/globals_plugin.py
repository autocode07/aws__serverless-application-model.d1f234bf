from samtranslator.public.sdk.template import SamTemplate
from samtranslator.public.plugins import BasePlugin
from samtranslator.public.exceptions import InvalidDocumentException

from samtranslator.plugins.globals.globals import Globals, InvalidGlobalsSectionException

_API_RESOURCE = "AWS::Serverless::Api"


class GlobalsPlugin(BasePlugin):
    """
    Plugin to process Globals section of a SAM template before the template is translated to CloudFormation.
    """

    def __init__(self):
        """
        Initialize the plugin
        """
        super(GlobalsPlugin, self).__init__()

    def on_before_transform_template(self, template_dict):
        """
        Hook method that runs before a template gets transformed. In this method, we parse and process Globals section
        from the template (if present).

        :param dict template_dict: SAM template as a dictionary
        """
        if not template_dict:
            return

        globals_section = template_dict.get("Globals")
        if not globals_section:
            return

        try:
            globals_obj = Globals(globals_section)
            globals_obj.merge(template_dict)
        except InvalidGlobalsSectionException as ex:
            raise InvalidDocumentException(str(ex))
