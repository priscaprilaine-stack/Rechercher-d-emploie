-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Hôte : 127.0.0.1
-- Généré le : jeu. 18 sep. 2025 à 12:53
-- Version du serveur : 10.4.32-MariaDB
-- Version de PHP : 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de données : `jobnet`
--

-- --------------------------------------------------------

--
-- Structure de la table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add Offre d\'emploi', 7, 'add_offreemploi'),
(26, 'Can change Offre d\'emploi', 7, 'change_offreemploi'),
(27, 'Can delete Offre d\'emploi', 7, 'delete_offreemploi'),
(28, 'Can view Offre d\'emploi', 7, 'view_offreemploi'),
(29, 'Can add Profil Candidat', 8, 'add_profilcandidat'),
(30, 'Can change Profil Candidat', 8, 'change_profilcandidat'),
(31, 'Can delete Profil Candidat', 8, 'delete_profilcandidat'),
(32, 'Can view Profil Candidat', 8, 'view_profilcandidat'),
(33, 'Can add user', 9, 'add_user'),
(34, 'Can change user', 9, 'change_user'),
(35, 'Can delete user', 9, 'delete_user'),
(36, 'Can view user', 9, 'view_user');

-- --------------------------------------------------------

--
-- Structure de la table `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$720000$0AnfQv5ss7amserUSHlGVu$Xlgb52pQ+RSVwPJjbl7KLtwXQKVs5ZuLb1qXjaVQHlQ=', '2025-09-17 10:04:34.892467', 1, 'admin', '', '', 'admin@gmail.com', 1, 1, '2025-09-17 07:23:18.609649');

-- --------------------------------------------------------

--
-- Structure de la table `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `django_admin_log`
--

INSERT INTO `django_admin_log` (`id`, `action_time`, `object_id`, `object_repr`, `action_flag`, `change_message`, `content_type_id`, `user_id`) VALUES
(1, '2025-09-17 07:26:13.252214', '2', 'ghost', 1, '[{\"added\": {}}]', 4, 1);

-- --------------------------------------------------------

--
-- Structure de la table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(7, 'jobnet', 'offreemploi'),
(8, 'jobnet', 'profilcandidat'),
(9, 'jobnet', 'user'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Structure de la table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-09-16 18:00:09.974877'),
(2, 'auth', '0001_initial', '2025-09-16 18:00:10.724922'),
(3, 'admin', '0001_initial', '2025-09-16 18:00:10.907699'),
(4, 'admin', '0002_logentry_remove_auto_add', '2025-09-16 18:00:10.908227'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2025-09-16 18:00:10.935900'),
(6, 'contenttypes', '0002_remove_content_type_name', '2025-09-16 18:00:11.010130'),
(7, 'auth', '0002_alter_permission_name_max_length', '2025-09-16 18:00:11.110366'),
(8, 'auth', '0003_alter_user_email_max_length', '2025-09-16 18:00:11.125892'),
(9, 'auth', '0004_alter_user_username_opts', '2025-09-16 18:00:11.142377'),
(10, 'auth', '0005_alter_user_last_login_null', '2025-09-16 18:00:11.207798'),
(11, 'auth', '0006_require_contenttypes_0002', '2025-09-16 18:00:11.210417'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2025-09-16 18:00:11.221138'),
(13, 'auth', '0008_alter_user_username_max_length', '2025-09-16 18:00:11.276102'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2025-09-16 18:00:11.294263'),
(15, 'auth', '0010_alter_group_name_max_length', '2025-09-16 18:00:11.311823'),
(16, 'auth', '0011_update_proxy_permissions', '2025-09-16 18:00:11.318186'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2025-09-16 18:00:11.338859'),
(18, 'jobnet', '0001_initial', '2025-09-16 18:00:11.447885'),
(19, 'sessions', '0001_initial', '2025-09-16 18:00:11.491108');

-- --------------------------------------------------------

--
-- Structure de la table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('23h05eqgzxkisc40owawuns2w5s5jgsl', 'eyJ1c2VyX2lkIjo0LCJ1c2VyX3R5cGUiOiJjYW5kaWRhdGUifQ:1uzC4U:GxrD2uEIi0PcJA1vwNd_ImzgLLHlX1RCrrriucdunFA', '2025-10-02 10:41:02.426491');

-- --------------------------------------------------------

--
-- Structure de la table `offreemploi`
--

CREATE TABLE `offreemploi` (
  `id` bigint(20) NOT NULL,
  `job_title` varchar(255) NOT NULL,
  `contract_type` varchar(50) NOT NULL,
  `location` varchar(255) NOT NULL,
  `company_name` varchar(255) NOT NULL,
  `sector` varchar(255) NOT NULL,
  `reference` varchar(100) NOT NULL,
  `company_description` longtext NOT NULL,
  `job_description` longtext NOT NULL,
  `missions` longtext NOT NULL,
  `context` varchar(50) NOT NULL,
  `education` varchar(255) NOT NULL,
  `experience` varchar(255) NOT NULL,
  `hierarchy_level` varchar(50) NOT NULL,
  `languages` varchar(255) NOT NULL,
  `technical_skills` longtext NOT NULL,
  `soft_skills` longtext NOT NULL,
  `specific_tools` longtext NOT NULL,
  `work_time` varchar(50) NOT NULL,
  `remote_work` varchar(50) NOT NULL,
  `travel` varchar(255) NOT NULL,
  `salary` varchar(100) NOT NULL,
  `start_date` date DEFAULT NULL,
  `contract_duration` varchar(100) NOT NULL,
  `benefits` longtext NOT NULL,
  `specific_criteria` longtext NOT NULL,
  `application_method` longtext NOT NULL,
  `cv_upload` varchar(100) DEFAULT NULL,
  `contact_email` varchar(254) NOT NULL,
  `contact_name` varchar(255) NOT NULL,
  `application_deadline` date DEFAULT NULL,
  `diversity` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `is_active` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `offreemploi`
--

INSERT INTO `offreemploi` (`id`, `job_title`, `contract_type`, `location`, `company_name`, `sector`, `reference`, `company_description`, `job_description`, `missions`, `context`, `education`, `experience`, `hierarchy_level`, `languages`, `technical_skills`, `soft_skills`, `specific_tools`, `work_time`, `remote_work`, `travel`, `salary`, `start_date`, `contract_duration`, `benefits`, `specific_criteria`, `application_method`, `cv_upload`, `contact_email`, `contact_name`, `application_deadline`, `diversity`, `created_at`, `updated_at`, `is_active`) VALUES
(1, 'informatique', 'CDD', 'aaaaa', 'ADVANCED RESEARCH AND TECHNOLOGY  FOR EXPERIMENTAL MOBILE MEDICAL INFORMATION', 'aaa', 'aaa', 'aaa', 'aaa', 'aaa', 'creation', 'aaa', 'aaa', 'senior', 'aaa', 'aa', 'aaa', 'aaa', 'temps-partiel', 'full-remote', 'aaa', 'aaa', '2025-09-18', 'aaa', 'aaa', 'aaa', 'aaaa', 'cvs/cv_QHYzVdG.pdf', 'fouda@gmail.com', 'fouda fouda', '2025-09-20', 'aaa', '2025-09-16 20:11:37.287438', '2025-09-18 10:04:17.706199', 0);

-- --------------------------------------------------------

--
-- Structure de la table `profilcandidat`
--

CREATE TABLE `profilcandidat` (
  `id` bigint(20) NOT NULL,
  `full_name` varchar(255) NOT NULL,
  `email` varchar(254) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `address` varchar(255) NOT NULL,
  `job_title` varchar(255) NOT NULL,
  `job_reference` varchar(100) DEFAULT NULL,
  `education_level` varchar(50) NOT NULL,
  `main_diploma` varchar(255) DEFAULT NULL,
  `institution` varchar(255) DEFAULT NULL,
  `graduation_year` int(11) DEFAULT NULL,
  `certifications` longtext DEFAULT NULL,
  `total_experience` varchar(50) DEFAULT NULL,
  `exp1_position` varchar(255) DEFAULT NULL,
  `exp1_company` varchar(255) DEFAULT NULL,
  `exp1_start` date DEFAULT NULL,
  `exp1_end` date DEFAULT NULL,
  `exp1_missions` longtext DEFAULT NULL,
  `exp2_position` varchar(255) DEFAULT NULL,
  `exp2_company` varchar(255) DEFAULT NULL,
  `exp2_start` date DEFAULT NULL,
  `exp2_end` date DEFAULT NULL,
  `exp2_missions` longtext DEFAULT NULL,
  `technical_skill1` varchar(100) DEFAULT NULL,
  `technical_level1` varchar(50) DEFAULT NULL,
  `technical_skill2` varchar(100) DEFAULT NULL,
  `technical_level2` varchar(50) DEFAULT NULL,
  `technical_skill3` varchar(100) DEFAULT NULL,
  `technical_level3` varchar(50) DEFAULT NULL,
  `soft_skills` longtext DEFAULT NULL,
  `language1` varchar(100) DEFAULT NULL,
  `language_level1` varchar(50) DEFAULT NULL,
  `language2` varchar(100) DEFAULT NULL,
  `language_level2` varchar(50) DEFAULT NULL,
  `cv` varchar(100) DEFAULT NULL,
  `portfolio` varchar(100) DEFAULT NULL,
  `motivation_letter` longtext DEFAULT NULL,
  `availability` date DEFAULT NULL,
  `mobility` varchar(50) DEFAULT NULL,
  `salary_expectations` varchar(100) DEFAULT NULL,
  `consent` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `is_active` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `profilcandidat`
--

INSERT INTO `profilcandidat` (`id`, `full_name`, `email`, `phone`, `address`, `job_title`, `job_reference`, `education_level`, `main_diploma`, `institution`, `graduation_year`, `certifications`, `total_experience`, `exp1_position`, `exp1_company`, `exp1_start`, `exp1_end`, `exp1_missions`, `exp2_position`, `exp2_company`, `exp2_start`, `exp2_end`, `exp2_missions`, `technical_skill1`, `technical_level1`, `technical_skill2`, `technical_level2`, `technical_skill3`, `technical_level3`, `soft_skills`, `language1`, `language_level1`, `language2`, `language_level2`, `cv`, `portfolio`, `motivation_letter`, `availability`, `mobility`, `salary_expectations`, `consent`, `created_at`, `updated_at`, `is_active`) VALUES
(1, 'chanel', 'fouda@gmail.com', '+33654212212', 'entrée carrière', 'management', 'aaa', 'bac+2', 'aaaa', 'aaa', 2024, 'aaa', '3-5', 'aaa', 'ADVANCED RESEARCH AND TECHNOLOGY  FOR EXPERIMENTAL MOBILE MEDICAL INFORMATION', NULL, NULL, 'aaa', 'aaa', 'ADVANCED RESEARCH AND TECHNOLOGY  FOR EXPERIMENTAL MOBILE MEDICAL INFORMATION', NULL, NULL, 'aa', 'aaaa', 'intermediaire', 'aaa', 'debutant', 'aaa', 'intermediaire', 'aaa', 'aaa', 'courant', 'aaa', 'courant', 'cvs/cv_GOqfBFa.pdf', 'portfolios/QUITUS_2023-2024.pdf', 'aaa', NULL, 'non', 'aaa', 1, '2025-09-16 18:05:00.141788', '2025-09-18 10:47:12.871867', 1);

-- --------------------------------------------------------

--
-- Structure de la table `user`
--

CREATE TABLE `user` (
  `id` bigint(20) NOT NULL,
  `user_type` varchar(20) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `email` varchar(255) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `confirm_password_hash` varchar(255) NOT NULL,
  `experience` varchar(20) DEFAULT NULL,
  `sector` varchar(50) DEFAULT NULL,
  `company` varchar(255) DEFAULT NULL,
  `position` varchar(100) DEFAULT NULL,
  `company_size` varchar(20) DEFAULT NULL,
  `terms` tinyint(1) NOT NULL,
  `newsletter` tinyint(1) NOT NULL,
  `signup_method` varchar(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `is_active` tinyint(1) NOT NULL DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `user`
--

INSERT INTO `user` (`id`, `user_type`, `first_name`, `last_name`, `email`, `phone`, `password_hash`, `confirm_password_hash`, `experience`, `sector`, `company`, `position`, `company_size`, `terms`, `newsletter`, `signup_method`, `created_at`, `updated_at`, `is_active`) VALUES
(3, 'recruiter', 'chanel', 'chanel', 'chanel@gmail.com', '698440666', 'pbkdf2_sha256$720000$jMmAV8wSIw1apYbLxqS8R9$h3CFFTHsnqxQ591woTgVtCZAetmZVb1GmB0qX2Fgieo=', 'pbkdf2_sha256$720000$jMmAV8wSIw1apYbLxqS8R9$h3CFFTHsnqxQ591woTgVtCZAetmZVb1GmB0qX2Fgieo=', NULL, NULL, 'ADVANCED RESEARCH AND TECHNOLOGY  FOR EXPERIMENTAL MOBILE MEDICAL INFORMATION', 'recruteur', 'small', 1, 1, 'form', '2025-09-16 22:41:19.054263', '2025-09-18 10:19:15.029263', 1),
(4, 'candidate', 'fouda', 'fouda', 'fouda@gmail.com', '+237656396040', 'pbkdf2_sha256$720000$FVE4Tap09rUBAP4PMFtCYV$wblb+g6zLTF0aNQaZ2mDpASZnqK11liDmSWSDL+uMnU=', 'pbkdf2_sha256$720000$6Pa1F9hMWH3AgqXIN75Fxx$CTieyXo04WXNfN/0nnq3VTZM5pb5T1hcdjcP8LEJhME=', 'intermediate', 'finance', NULL, NULL, NULL, 1, 1, 'form', '2025-09-18 10:40:43.324033', '2025-09-18 10:40:43.324033', 1);

--
-- Index pour les tables déchargées
--

--
-- Index pour la table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Index pour la table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Index pour la table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Index pour la table `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Index pour la table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Index pour la table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Index pour la table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Index pour la table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Index pour la table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Index pour la table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Index pour la table `offreemploi`
--
ALTER TABLE `offreemploi`
  ADD PRIMARY KEY (`id`);

--
-- Index pour la table `profilcandidat`
--
ALTER TABLE `profilcandidat`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Index pour la table `user`
--
ALTER TABLE `user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT pour les tables déchargées
--

--
-- AUTO_INCREMENT pour la table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT pour la table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT pour la table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=37;

--
-- AUTO_INCREMENT pour la table `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT pour la table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT pour la table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT pour la table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT pour la table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT pour la table `offreemploi`
--
ALTER TABLE `offreemploi`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `profilcandidat`
--
ALTER TABLE `profilcandidat`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `user`
--
ALTER TABLE `user`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Contraintes pour les tables déchargées
--

--
-- Contraintes pour la table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Contraintes pour la table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Contraintes pour la table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Contraintes pour la table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Contraintes pour la table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
