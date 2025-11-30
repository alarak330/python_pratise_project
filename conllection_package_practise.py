from collections import deque, defaultdict
from typing import Tuple, List, DefaultDict, Dict
import logging


def get_logger():
    """
    get logger
    :return: logger
    """
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)

    console_handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    return logger


logger = get_logger()


def convert_directed_graph(edge_list: List[Tuple[str, str]]) -> DefaultDict[str, set[str]]:
    """
    convert edge list to directed graph
    :param edge_list: a list of edge tuples
    :return: directed graph
    """
    directed_graph = defaultdict(set)
    for start, end in edge_list:
        directed_graph[start].add(end)
    return directed_graph


def convert_undirected_graph(edge_list: List[Tuple[str, str]]) -> DefaultDict[str, set[str]]:
    """
    convert edge list to undirected graph
    :param edge_list: a list of edge tuples
    :return: undirected graph
    """
    undirected_graph = defaultdict(set)
    for start, end in edge_list:
        undirected_graph[start].add(end)
        undirected_graph[end].add(start)
    return undirected_graph


def convert_reverse_directed_graph(edge_list: List[Tuple[str, str]]) -> DefaultDict[str, set[str]]:
    """
    convert edge list to reverse directed graph
    :param edge_list: list of edge tuples
    :return: reverse directed graph
    """
    reverse_directed_graph = defaultdict(set)
    for start, end in edge_list:
        reverse_directed_graph[end].add(start)
    return reverse_directed_graph


class SocialNetwork:

    def __init__(self, edge_list: List[Tuple[str, str]]) -> None:
        self.adjacency_list = convert_directed_graph(edge_list)
        self.ud_adjacency_list = convert_undirected_graph(edge_list)
        self.rev_ud_adjacency_list = convert_reverse_directed_graph(edge_list)

    def add_user(self, user_id: str) -> None:
        if self.ud_adjacency_list.get(user_id) is None:
            self.ud_adjacency_list[user_id] = set()
            self.rev_ud_adjacency_list[user_id] = set()
            self.adjacency_list[user_id] = set()
            logger.info(f"add user {user_id} to SocialNetwork")
        else:
            logger.info(f"user {user_id} is already in SocialNetwork")

    def follow(self, from_user: str, to_user: str) -> None:
        self.adjacency_list[from_user].add(to_user)
        self.ud_adjacency_list[to_user].add(from_user)
        self.ud_adjacency_list[from_user].add(to_user)
        self.rev_ud_adjacency_list[to_user].add(from_user)
        logger.info(f"user '{from_user}' follow '{to_user}'")

    def get_followers(self, user_id: str) -> Tuple[str, ...] | None:
        for user, followers in self.rev_ud_adjacency_list.items():
            if user == user_id:
                res = tuple(sorted(followers))
                logger.info(f"user '{user}' 's followers '{res}'")
                return res
        logger.info(f"user '{user_id}' doesn't find any followers'")
        return None

    def get_following(self, user_id):
        for user, following in self.adjacency_list.items():
            if user == user_id:
                res = tuple(sorted(following))
                logger.info(f"user '{user}' 's following '{res}'")
                return res
        logger.info(f"user '{user_id}' doesn't find any following")
        return None

class CommunityDetector:
    @staticmethod
    def find_connected_components(user : str, social_network: SocialNetwork):
        """
        find connected components, use BFS to find connected components
        :param social_network: social network
        :param user: who want find connected components
        :return:
        """
        queue : deque[str] = deque()
        visited : DefaultDict[str,int] = defaultdict(int)
        visited[user] = 1
        for connected_users in social_network.ud_adjacency_list[user]:
            queue.append(connected_users)
            visited[connected_users] = 1
            logger.info(f"user '{user}' --- '{connected_users}'")
        while queue:
            pop_element = queue.popleft()
            for cu in social_network.ud_adjacency_list[pop_element]:
                if not visited.get(cu):
                    logger.info(f"user '{pop_element}' --- '{cu}'")
                    queue.append(cu)
                    visited[cu] = 1


    def label_propagation(self):
        """标签传播算法"""
        pass

    def detect_communities(self):
        """主社区发现方法"""
        pass


class RecommendationEngine:
    def recommend_friends(self, user_id, max_recommendations=10):
        """好友推荐"""
        pass

    def recommend_communities(self, user_id):
        """社区推荐"""
        pass

    def find_similar_users(self, user_id):
        """寻找相似用户"""
        pass


class InfluenceAnalyzer:
    @staticmethod
    def find_key_users():
        """发现关键用户"""
        pass


def main():
    edge: List[Tuple[str, str]] = [('A', 'B'), ('A', 'D'),
                                   ('B', 'C'), ('B', 'E'),
                                   ('C', 'A'), ('C', 'B'), ('C', 'D'),
                                   ('D', 'A'), ('D', 'B'),
                                   ('E', 'D')]
    sn = SocialNetwork(edge)
    cd = CommunityDetector()
    cd.find_connected_components(user='A', social_network=sn)
if __name__ == '__main__':
    main()
