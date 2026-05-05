import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class NoeudB(Node):

    def __init__(self):
        super().__init__('noeud_b')

        # Subscriber : reçoit le compteur de noeud_a
        self.subscription = self.create_subscription(
            Int32,
            '/compteur',
            self.callback_compteur,
            10
        )

        # Publisher : renvoie la valeur doublée à noeud_a
        self.publisher_ = self.create_publisher(Int32, '/compteur_double', 10)

        self.get_logger().info('Noeud B démarré — en attente de valeurs...')

    def callback_compteur(self, msg):
        valeur_recue = msg.data
        valeur_double = valeur_recue * 2

        self.get_logger().info(f'[B] Reçu → {valeur_recue}  |  Renvoyé (x2) → {valeur_double}')

        # Publication de la valeur doublée
        msg_retour = Int32()
        msg_retour.data = valeur_double
        self.publisher_.publish(msg_retour)


def main(args=None):
    rclpy.init(args=args)
    node = NoeudB()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
